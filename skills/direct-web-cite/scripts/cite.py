import argparse
import difflib
import html
import http.client
import json
import re
import ssl
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)
NEAR_EXACT_THRESHOLD = 0.92
HINT_THRESHOLD = 0.55
PUNCT_TRANSLATION = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u00a0": " ",
    }
)
UNSAFE_TAGS = {
    "script",
    "iframe",
    "frame",
    "frameset",
    "object",
    "embed",
    "applet",
    "base",
    "noscript",
}
SAFE_URL_SCHEMES = {"http", "https", "mailto", ""}
SAFE_DATA_IMAGE_RE = re.compile(r"^data:image/(png|jpeg|gif|webp|avif);base64,", re.I)
DANGEROUS_CSS_RE = re.compile(r"(javascript\s*:|expression\s*\(|vbscript\s*:)", re.I)
STYLE_CLOSE_RE = re.compile(r"</style", re.I)

try:
    import certifi

    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CONTEXT = ssl.create_default_context()


def fetch_url(url: str, cache: dict) -> str:
    if url in cache:
        return cache[url]
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, context=SSL_CONTEXT, timeout=15) as resp:
        content = resp.read()
        charset = resp.headers.get_content_charset() or "utf-8"
        text = content.decode(charset, errors="replace")
        cache[url] = text
        return text


def normalize_whitespace(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def rewrite_css_urls(css_text: str, base_url: str) -> str:
    url_pattern = re.compile(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", re.IGNORECASE)

    def _replace(match):
        rel = match.group(2).strip()
        if not rel or rel.startswith("data:"):
            return match.group(0)
        abs_url = urllib.parse.urljoin(base_url, rel)
        return f'url("{abs_url}")'

    return url_pattern.sub(_replace, css_text)


def is_safe_url(value: str) -> bool:
    stripped = re.sub(r"[\x00-\x20]+", "", value).strip()
    if not stripped or stripped.startswith("#"):
        return True
    if SAFE_DATA_IMAGE_RE.match(stripped):
        return True
    return urllib.parse.urlparse(stripped).scheme.lower() in SAFE_URL_SCHEMES


def sanitize_css(css_text: str) -> str:
    cleaned = DANGEROUS_CSS_RE.sub("", css_text)
    return STYLE_CLOSE_RE.sub(r"<\/style", cleaned)


def sanitize_html(container: Tag) -> None:
    for tag in list(container.find_all(UNSAFE_TAGS)):
        tag.decompose()
    for tag in [container, *container.find_all(True)]:
        for attr in list(tag.attrs):
            attr_lower = attr.lower()
            if attr_lower.startswith("on") or attr_lower in {"srcdoc", "formaction"}:
                del tag[attr]
                continue
            val = tag[attr]
            if attr_lower in {"href", "src", "xlink:href", "action"}:
                if isinstance(val, str) and not is_safe_url(val):
                    del tag[attr]
            elif attr_lower == "srcset" and isinstance(val, str):
                safe_parts = [
                    part.strip()
                    for part in val.split(",")
                    if part.strip() and is_safe_url(part.strip().split()[0])
                ]
                if safe_parts:
                    tag[attr] = ", ".join(safe_parts)
                else:
                    del tag[attr]
            elif attr_lower == "style" and isinstance(val, str):
                tag[attr] = sanitize_css(val)


def extract_page_styles(soup: BeautifulSoup, base_url: str) -> list:
    style_elements = []

    for link in soup.find_all("link"):
        rel = link.get("rel")
        if not rel:
            continue
        rel_list = [r.lower() for r in (rel if isinstance(rel, list) else [rel])]
        if "stylesheet" in rel_list or (
            "preload" in rel_list and (link.get("as") or "").lower() == "style"
        ):
            href = link.get("href")
            if href:
                abs_href = urllib.parse.urljoin(base_url, href)
                if urllib.parse.urlparse(abs_href).scheme.lower() not in {
                    "http",
                    "https",
                }:
                    continue
                crossorigin = (
                    ' crossorigin="anonymous"' if link.get("crossorigin") else ""
                )
                style_elements.append(
                    f'<link rel="stylesheet" href="{html.escape(abs_href)}"{crossorigin}>'
                )

    for style in soup.find_all("style"):
        css_content = style.string or style.get_text() or ""
        if css_content.strip():
            fixed_css = sanitize_css(rewrite_css_urls(css_content, base_url))
            style_elements.append(f"<style>\n{fixed_css}\n</style>")

    return style_elements


def resolve_relative_urls(soup: Tag, base_url: str):
    for tag in soup.find_all(True):
        if tag.get("src"):
            tag["src"] = urllib.parse.urljoin(base_url, tag["src"])
        if tag.get("href"):
            tag["href"] = urllib.parse.urljoin(base_url, tag["href"])
        if tag.get("srcset"):
            parts = tag["srcset"].split(",")
            fixed_parts = []
            for part in parts:
                sub = part.strip().split()
                if sub:
                    sub[0] = urllib.parse.urljoin(base_url, sub[0])
                    fixed_parts.append(" ".join(sub))
            tag["srcset"] = ", ".join(fixed_parts)
        if tag.get("style"):
            tag["style"] = rewrite_css_urls(tag["style"], base_url)


def get_visible_text_nodes(container: Tag):
    ignored_tags = {"script", "style", "noscript", "meta", "link", "head"}
    nodes = []
    for elem in container.descendants:
        if isinstance(elem, NavigableString):
            if elem.parent and elem.parent.name in ignored_tags:
                continue
            text = str(elem)
            if text:
                nodes.append(elem)
    return nodes


def build_text_index(container: Tag):
    nodes = get_visible_text_nodes(container)
    text_spans = []
    full_text_parts = []
    cursor = 0
    for node in nodes:
        node_text = str(node)
        start = cursor
        end = cursor + len(node_text)
        text_spans.append((start, end, node))
        full_text_parts.append(node_text)
        cursor = end
    return "".join(full_text_parts), text_spans


def build_normalized_index(full_text: str) -> tuple[str, list[int], list[int]]:
    norm_chars: list[str] = []
    raw_starts: list[int] = []
    raw_ends: list[int] = []
    for m in re.finditer(r"\S+|\s+", full_text):
        token = m.group(0)
        if token.isspace():
            if norm_chars:
                norm_chars.append(" ")
                raw_starts.append(m.start())
                raw_ends.append(m.end())
        else:
            for idx, ch in enumerate(token):
                norm_chars.append(ch)
                raw_starts.append(m.start() + idx)
                raw_ends.append(m.start() + idx + 1)
    if norm_chars and norm_chars[-1] == " ":
        norm_chars.pop()
        raw_starts.pop()
        raw_ends.pop()
    return "".join(norm_chars), raw_starts, raw_ends


def match_quote_span(
    full_text: str, query: str
) -> tuple[tuple[int, int, str] | None, str | None, float]:
    norm_query = normalize_whitespace(query)
    if not norm_query:
        return None, None, 0.0

    # Step 1: Direct substring search
    idx = full_text.find(query)
    if idx != -1:
        return (idx, idx + len(query), query), None, 1.0

    # Step 2: Whitespace/case/punctuation-folded exact search
    norm_full, raw_starts, raw_ends = build_normalized_index(full_text)
    if not norm_full:
        return None, None, 0.0

    q_fold = norm_query.translate(PUNCT_TRANSLATION).lower()
    full_fold = norm_full.translate(PUNCT_TRANSLATION).lower()

    fold_idx = full_fold.find(q_fold)
    if fold_idx != -1:
        r_start = raw_starts[fold_idx]
        r_end = raw_ends[fold_idx + len(q_fold) - 1]
        return (r_start, r_end, full_text[r_start:r_end]), None, 1.0

    # Step 3: Two-threshold local fuzzy alignment (>= 0.92 accepts, >= 0.55 hints)
    words = (
        sorted(
            [w for w in re.findall(r"\w+", q_fold) if len(w) > 3],
            key=len,
            reverse=True,
        )
        or q_fold.split()
    )

    best_ratio = 0.0
    best_raw_span: tuple[int, int] | None = None
    min_block = min(3, len(q_fold))

    for anchor_word in words[:3]:
        for anchor_m in re.finditer(re.escape(anchor_word), full_fold):
            mid = anchor_m.start()
            w_start = max(0, mid - len(q_fold) - 80)
            w_end = min(len(full_fold), mid + len(q_fold) + 80)
            cand_fold = full_fold[w_start:w_end]

            blocks = [
                b
                for b in difflib.SequenceMatcher(
                    None, q_fold, cand_fold, autojunk=False
                ).get_matching_blocks()
                if b.size >= min_block
            ]
            if not blocks:
                continue

            b_first = blocks[0].b
            b_last = blocks[-1].b + blocks[-1].size
            ratio = difflib.SequenceMatcher(
                None, q_fold, cand_fold[b_first:b_last], autojunk=False
            ).ratio()
            if ratio > best_ratio:
                best_ratio = ratio
                best_raw_span = (
                    raw_starts[w_start + b_first],
                    raw_ends[w_start + b_last - 1],
                )

    if best_raw_span and best_ratio >= NEAR_EXACT_THRESHOLD:
        r_start, r_end = best_raw_span
        return (r_start, r_end, full_text[r_start:r_end]), None, best_ratio

    if best_raw_span and best_ratio >= HINT_THRESHOLD:
        r_start, r_end = best_raw_span
        return None, normalize_whitespace(full_text[r_start:r_end]), best_ratio

    return None, None, best_ratio


def find_all_occurrences(full_text: str, query: str):
    norm_query = normalize_whitespace(query)
    if not norm_query:
        return []
    tokens = [re.escape(tok) for tok in norm_query.split(" ")]
    pattern = r"\s+".join(tokens)
    return [
        (m.start(), m.end())
        for m in re.finditer(pattern, full_text, flags=re.IGNORECASE)
    ]


def find_tightest_bounds(
    full_text: str, start_phrase: str, end_phrase: str, q_start: int, q_end: int
):
    starts = find_all_occurrences(full_text, start_phrase)
    ends = find_all_occurrences(full_text, end_phrase)

    if not starts or not ends:
        return None

    valid_starts = [s for s in starts if s[0] <= q_start]
    valid_ends = [e for e in ends if e[1] >= q_end]

    if not valid_starts or not valid_ends:
        return None

    best_start = max(valid_starts, key=lambda s: s[0])
    best_end = min(valid_ends, key=lambda e: e[1])

    if best_start[0] <= q_start and best_end[1] >= q_end:
        return (best_start[0], best_end[1])
    return None


def get_lca(node_a: Tag, node_b: Tag) -> Tag:
    parents_a = []
    curr = node_a
    while curr is not None:
        parents_a.append(curr)
        curr = curr.parent

    curr = node_b
    while curr is not None:
        if curr in parents_a:
            return curr
        curr = curr.parent

    return node_a.parent if node_a.parent else node_a


def wrap_text_spans_with_marks(
    soup: BeautifulSoup, text_spans: list, highlight_ranges: list
):
    sorted_ranges = sorted(highlight_ranges, key=lambda r: r[0])

    for span_start, span_end, node in text_spans:
        node_ranges = []
        for r_start, r_end in sorted_ranges:
            if r_end <= span_start or r_start >= span_end:
                continue
            rel_start = max(0, r_start - span_start)
            rel_end = min(span_end - span_start, r_end - span_start)
            if rel_start < rel_end:
                node_ranges.append((rel_start, rel_end))

        if not node_ranges or not node.parent:
            continue

        orig_text = str(node)
        new_items = []
        last_idx = 0
        for rel_s, rel_e in node_ranges:
            if rel_s > last_idx:
                new_items.append(NavigableString(orig_text[last_idx:rel_s]))
            mark_tag = soup.new_tag("mark")
            mark_tag.string = orig_text[rel_s:rel_e]
            new_items.append(mark_tag)
            last_idx = rel_e

        if last_idx < len(orig_text):
            new_items.append(NavigableString(orig_text[last_idx:]))

        node.replace_with(*new_items)


def process_citation(item: dict, soup: BeautifulSoup, base_url: str):
    quotes_input = item.get("quotes")
    if quotes_input is None:
        single_q = item.get("quote", "").strip()
        quotes = [single_q] if single_q else []
    elif isinstance(quotes_input, list):
        quotes = [q.strip() for q in quotes_input if isinstance(q, str) and q.strip()]
    elif isinstance(quotes_input, str):
        quotes = [quotes_input.strip()] if quotes_input.strip() else []
    else:
        quotes = []

    if not quotes:
        return {
            "status": "missing",
            "error": "No quote or quotes provided in citation request",
            "quotes": [],
            "url": base_url,
        }

    start_phrase = item.get("start", "").strip()
    end_phrase = item.get("end", "").strip()

    full_text, text_spans = build_text_index(soup.body or soup)
    if not text_spans:
        return {
            "status": "missing",
            "error": "Page has no visible text",
            "quotes": quotes,
            "url": base_url,
        }

    matched_ranges = []
    matched_quotes = []

    for q in quotes:
        q_match, closest_hint, ratio = match_quote_span(full_text, q)
        if not q_match:
            hint_msg = (
                f' Closest text on page ({ratio:.0%} match): "{closest_hint}"'
                if closest_hint
                else ""
            )
            return {
                "status": "missing",
                "error": f'Quote not found on page: "{q}".{hint_msg}',
                "quotes": quotes,
                "url": base_url,
            }
        q_start, q_end, m_quote = q_match
        matched_ranges.append((q_start, q_end))
        matched_quotes.append(m_quote)

    overall_min = min(r[0] for r in matched_ranges)
    overall_max = max(r[1] for r in matched_ranges)

    slice_start, slice_end = overall_min, overall_max

    if start_phrase and end_phrase:
        tightest = find_tightest_bounds(
            full_text, start_phrase, end_phrase, overall_min, overall_max
        )
        if not tightest:
            return {
                "status": "missing",
                "error": (
                    f'Bounds mismatch: Could not find enclosing bounds "{start_phrase}"'
                    f' and "{end_phrase}" around quotes'
                ),
                "quotes": quotes,
                "url": base_url,
            }
        slice_start, slice_end = tightest

    start_node = None
    end_node = None
    for span_start, span_end, node in text_spans:
        if span_start <= slice_start < span_end:
            start_node = node
        if span_start < slice_end <= span_end:
            end_node = node

    if not start_node or not end_node:
        start_node = start_node or text_spans[0][2]
        end_node = end_node or text_spans[-1][2]

    lca = get_lca(start_node.parent or start_node, end_node.parent or end_node)

    wrap_text_spans_with_marks(soup, text_spans, matched_ranges)
    resolve_relative_urls(lca, base_url)
    sanitize_html(lca)

    return {
        "status": "found",
        "html_content": str(lca),
        "quotes": matched_quotes,
        "url": base_url,
    }


def render_html_page(results: list, page_styles: dict) -> str:
    all_style_elements = []
    seen_styles = set()
    for styles in page_styles.values():
        for s in styles:
            if s not in seen_styles:
                seen_styles.add(s)
                all_style_elements.append(s)

    head_styles = "\n  ".join(all_style_elements)

    cards = []
    for idx, res in enumerate(results, start=1):
        url = res.get("url", "")
        escaped_url = html.escape(url)

        if res["status"] == "found":
            cards.append(
                f'<div style="margin-bottom: 2.5rem; border: 1px solid #ddd; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,0.06); background-color: #fff;">\n'
                f'  <div style="background-color: #f7f7f9; border-bottom: 1px solid #e1e4e8; padding: 0.75rem 1rem; font-family: system-ui, -apple-system, sans-serif; font-size: 0.9rem;">\n'
                f'    <strong>Citation #{idx}</strong> — Source: <a href="{escaped_url}" target="_blank" rel="noopener noreferrer" style="color: #0366d6; text-decoration: underline;">{escaped_url}</a>\n'
                f"  </div>\n"
                f'  <div style="padding: 1.5rem; overflow-x: auto;">\n'
                f'    {res["html_content"]}\n'
                f"  </div>\n"
                f"</div>"
            )
        else:
            err = html.escape(res.get("error", "Failed to extract citation"))
            quotes_list = res.get("quotes", [])
            q_display = (
                ", ".join(f'"{q}"' for q in quotes_list)
                if quotes_list
                else res.get("quote", "")
            )
            escaped_q = html.escape(q_display)
            cards.append(
                f'<div style="margin-bottom: 2.5rem; border: 1px solid #d9534f; border-radius: 8px; overflow: hidden; background-color: #fff0f0; box-shadow: 0 1px 4px rgba(0,0,0,0.06);">\n'
                f'  <div style="background-color: #fce8e6; border-bottom: 1px solid #f5c6cb; padding: 0.75rem 1rem; font-family: system-ui, -apple-system, sans-serif; font-size: 0.9rem;">\n'
                f'    <strong style="color: #a94442;">Citation #{idx} [FAILED]</strong> — Source: <a href="{escaped_url}" target="_blank" rel="noopener noreferrer" style="color: #0366d6;">{escaped_url}</a>\n'
                f"  </div>\n"
                f'  <div style="padding: 1.25rem; font-family: system-ui, -apple-system, sans-serif;">\n'
                f'    <p style="color: #a94442; margin: 0 0 0.5rem 0; font-weight: 500;">{err}</p>\n'
                f'    <p style="margin: 0;"><strong>Requested Quote(s):</strong> <code style="background-color: rgba(0,0,0,0.05); padding: 0.2rem 0.4rem; border-radius: 4px;">{escaped_q}</code></p>\n'
                f"  </div>\n"
                f"</div>"
            )

    body_content = "\n".join(cards)
    return (
        "<!DOCTYPE html>\n"
        "<html>\n"
        "<head>\n"
        '  <meta charset="utf-8">\n'
        "  <title>Direct Web Citations</title>\n"
        f"  {head_styles}\n"
        "  <style>\n"
        "    mark {\n"
        "      background-color: #fff3a8 !important;\n"
        "      color: inherit !important;\n"
        "      padding: 0.1em 0.25em !important;\n"
        "      border-radius: 3px !important;\n"
        "      box-shadow: 0 0 0 1px rgba(217, 119, 6, 0.25) !important;\n"
        "    }\n"
        "  </style>\n"
        "</head>\n"
        '<body style="margin: 1.5rem; background-color: #fafbfc;">\n'
        f"{body_content}\n"
        "</body>\n"
        "</html>\n"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Verify and extract verbatim citations from live web pages."
    )
    parser.add_argument(
        "--input-file",
        help="Path to JSON input file. If omitted, input is read from sys.stdin.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path where output HTML artifact will be saved.",
    )
    args = parser.parse_args()

    if args.input_file:
        data = json.loads(Path(args.input_file).read_text(encoding="utf-8"))
    else:
        data = json.load(sys.stdin)

    if isinstance(data, dict):
        citations = data.get("citations", [])
    elif isinstance(data, list):
        citations = data
    else:
        sys.stderr.write("Error: Input JSON must be a list or dict with 'citations'\n")
        sys.exit(2)

    cache = {}
    page_styles = {}
    results = []
    has_failure = False

    for item in citations:
        url = item.get("url")
        if not url:
            results.append(
                {
                    "status": "missing",
                    "error": "Missing URL field",
                    "quote": item.get("quote", ""),
                    "url": "",
                }
            )
            has_failure = True
            continue

        try:
            raw_html = fetch_url(url, cache)
            soup = BeautifulSoup(raw_html, "html.parser")
            if url not in page_styles:
                page_styles[url] = extract_page_styles(soup, url)
            res = process_citation(item, soup, url)
            results.append(res)
            if res["status"] != "found":
                has_failure = True
        except (OSError, http.client.HTTPException, ValueError) as e:
            results.append(
                {
                    "status": "missing",
                    "error": f"Failed to fetch or parse {url}: {e}",
                    "quote": item.get("quote", ""),
                    "url": url,
                }
            )
            has_failure = True

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_html_page(results, page_styles), encoding="utf-8")

    if has_failure:
        sys.stderr.write(
            "Citations processed with one or more missing/hallucinated items. HTML written to output.\n"
        )
        sys.exit(1)
    else:
        sys.stdout.write(
            f"Successfully verified all {len(results)} citation(s). HTML written to {args.output}\n"
        )
        sys.exit(0)


if __name__ == "__main__":
    main()
