"""
Pure-Python, dependency-free Markdown and structured text helpers.

Avoids external packages so Cenuta FTP deployments stay self-contained.
All raw HTML is escaped before formatting to prevent XSS injection.
"""

from __future__ import annotations

import html
import re


_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
_BOLD_RE = re.compile(r'\*\*(.+?)\*\*')
_ITALIC_RE = re.compile(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)')
_INLINE_CODE_RE = re.compile(r'`([^`]+)`')
_ORDERED_RE = re.compile(r'^\d+\.\s+(.*)$')


def split_technologies(raw: str) -> list[str]:
    """
    Split a comma-separated technology string while respecting parentheses.

    Example: "Python, PyTorch Geometric (GCN, GraphSAGE, GAT, GIN), NetworkX"
    yields ["Python", "PyTorch Geometric (GCN, GraphSAGE, GAT, GIN)", "NetworkX"].
    """
    if not raw:
        return []

    items: list[str] = []
    current: list[str] = []
    depth = 0

    for ch in raw:
        if ch == '(':
            depth += 1
            current.append(ch)
        elif ch == ')':
            depth = max(0, depth - 1)
            current.append(ch)
        elif ch == ',' and depth == 0:
            token = ''.join(current).strip()
            if token:
                items.append(token)
            current = []
        else:
            current.append(ch)

    tail = ''.join(current).strip()
    if tail:
        items.append(tail)
    return items


def parse_metrics(raw: str) -> list[tuple[str, str]]:
    """
    Parse newline-delimited "Label | Value" lines into (label, value) pairs.
    Lines without '|' are skipped cleanly.
    """
    if not raw:
        return []

    pairs: list[tuple[str, str]] = []
    for line in raw.splitlines():
        cleaned = line.strip()
        if not cleaned or '|' not in cleaned:
            continue
        label, value = cleaned.split('|', 1)
        label = label.strip()
        value = value.strip()
        if label and value:
            pairs.append((label, value))
    return pairs


def _is_safe_url(url: str) -> bool:
    """Allow only http(s), mailto, and relative site paths."""
    lower = url.strip().lower()
    if lower.startswith(('http://', 'https://', 'mailto:', '/')):
        return True
    return False


def _format_inline(escaped_text: str) -> str:
    """
    Format inline Markdown on already HTML-escaped text.
    Inline code spans are extracted first so symbols inside backticks
    are not interpreted as bold/italic/links.
    """
    code_slots: list[str] = []

    def _stash_code(match: re.Match[str]) -> str:
        code_slots.append(f'<code>{match.group(1)}</code>')
        return f'\x00CODE{len(code_slots) - 1}\x00'

    text = _INLINE_CODE_RE.sub(_stash_code, escaped_text)

    def _replace_link(match: re.Match[str]) -> str:
        label = match.group(1)
        raw_url = html.unescape(match.group(2)).strip()
        if not _is_safe_url(raw_url):
            return label
        safe_href = html.escape(raw_url, quote=True)
        extra = ' target="_blank" rel="noopener noreferrer"' if raw_url.startswith(('http://', 'https://')) else ''
        return f'<a href="{safe_href}"{extra}>{label}</a>'

    text = _LINK_RE.sub(_replace_link, text)
    text = _BOLD_RE.sub(r'<strong>\1</strong>', text)
    text = _ITALIC_RE.sub(r'<em>\1</em>', text)

    for idx, snippet in enumerate(code_slots):
        text = text.replace(f'\x00CODE{idx}\x00', snippet)
    return text


def render_markdown(text: str) -> str:
    """
    Convert a subset of Markdown into semantic, XSS-safe HTML.

    Supports: fenced code blocks, headings (##, ###), blockquotes (>),
    unordered lists (-, *), ordered lists (1.), horizontal rules (---),
    paragraphs, links, **bold**, *italic*, and `inline code`.
    """
    if not text or not text.strip():
        return ''

    lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    out: list[str] = []
    paragraph_buf: list[str] = []
    list_type: str | None = None
    in_code = False
    code_lang = ''
    code_buf: list[str] = []
    quote_buf: list[str] = []

    def flush_paragraph() -> None:
        if paragraph_buf:
            joined = ' '.join(paragraph_buf)
            out.append(f'<p>{_format_inline(html.escape(joined))}</p>')
            paragraph_buf.clear()

    def flush_list() -> None:
        nonlocal list_type
        if list_type:
            out.append(f'</{list_type}>')
            list_type = None

    def flush_quote() -> None:
        if quote_buf:
            joined = ' '.join(quote_buf)
            out.append(f'<blockquote><p>{_format_inline(html.escape(joined))}</p></blockquote>')
            quote_buf.clear()

    for line in lines:
        stripped = line.strip()

        if stripped.startswith('```'):
            if in_code:
                escaped_code = html.escape('\n'.join(code_buf))
                cls = f' class="language-{html.escape(code_lang, quote=True)}"' if code_lang else ''
                out.append(f'<pre><code{cls}>{escaped_code}</code></pre>')
                code_buf.clear()
                code_lang = ''
                in_code = False
            else:
                flush_paragraph()
                flush_list()
                flush_quote()
                in_code = True
                code_lang = re.sub(r'[^a-zA-Z0-9_-]', '', stripped[3:].strip())
            continue

        if in_code:
            code_buf.append(line)
            continue

        if not stripped:
            flush_paragraph()
            flush_list()
            flush_quote()
            continue

        if stripped in ('---', '***', '___'):
            flush_paragraph()
            flush_list()
            flush_quote()
            out.append('<hr>')
            continue

        if stripped.startswith('#'):
            hash_count = len(stripped) - len(stripped.lstrip('#'))
            heading_text = stripped[hash_count:].strip()
            if 1 <= hash_count <= 4 and heading_text:
                flush_paragraph()
                flush_list()
                flush_quote()
                tag = 'h2' if hash_count <= 2 else f'h{hash_count}'
                out.append(f'<{tag}>{_format_inline(html.escape(heading_text))}</{tag}>')
                continue

        if stripped.startswith('>'):
            flush_paragraph()
            flush_list()
            quote_buf.append(stripped[1:].strip())
            continue
        else:
            flush_quote()

        if stripped.startswith(('- ', '* ')):
            flush_paragraph()
            if list_type != 'ul':
                flush_list()
                list_type = 'ul'
                out.append('<ul>')
            item = stripped[2:].strip()
            out.append(f'<li>{_format_inline(html.escape(item))}</li>')
            continue

        ordered_match = _ORDERED_RE.match(stripped)
        if ordered_match:
            flush_paragraph()
            if list_type != 'ol':
                flush_list()
                list_type = 'ol'
                out.append('<ol>')
            out.append(f'<li>{_format_inline(html.escape(ordered_match.group(1).strip()))}</li>')
            continue

        flush_list()
        paragraph_buf.append(stripped)

    if in_code:
        escaped_code = html.escape('\n'.join(code_buf))
        cls = f' class="language-{html.escape(code_lang, quote=True)}"' if code_lang else ''
        out.append(f'<pre><code{cls}>{escaped_code}</code></pre>')
    flush_paragraph()
    flush_list()
    flush_quote()

    return '\n'.join(out)


def estimate_reading_minutes(text: str) -> int:
    """Estimate reading duration in minutes at ~190 words per minute."""
    if not text:
        return 1
    words = re.findall(r'\S+', text)
    return max(1, round(len(words) / 190))
