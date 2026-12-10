
import ast, io, re, sys

BASE = "\033[93m"
STR_C = "\033[32m"
BOOL_C = "\033[3m"
FLT_C = "\033[94m"
INT_C = "\033[34m"
OP_C = "\033[96m"
KW_C = "\033[93m"      # code keywords: for, in, if, elif, else, continue, import, etc.
FUNC_C = "\033[1m"    # Function/method calls follows '('
FADE_C = "\033[5m"
ROW_COL_7 = "\033[4m"
MD_C = "\033[3m"
RESET = "\033[0m"

KEYWORDS = (
    "False|None|True|and|as|assert|async|await|break|class|continue|"
    "def|del|elif|else|except|finally|for|from|global|if|import|in|"
    "is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield"
)

TOKEN_RE = re.compile(
    rf"""
    (?P<str>`[^`]*`|(?:[rRfFbBuU]{{0,2}})(?:'''[\s\S]*?'''|\"\"\"[\s\S]*?\"\"\"|\'[^\'\\\n]*(?:\\.[^\'\\\n]*)*\'|\"[^\"\\\n]*(?:\\.[^\"\\\n]*)*\"))
    |(?P<bool>\b(?:True|False|None)\b)
    |(?P<kw>\b(?:{KEYWORDS})\b)
    |(?P<func>\b[A-Za-z_][A-Za-z0-9_]*(?=\s*\())
    |(?P<float>\b\d+\.\d+\b)
    |(?P<int>\b\d+\b)
    |(?P<op>==|!=|<=|>=|\*\*|//|[=+\-*/<>])
    """,
    re.VERBOSE,
)

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def render_colored(raw: str) -> str:
    n = len(raw)
    colors = [BASE] * n

    # 1. Dim/fade right after '=' until ')' or newline
    i = 0
    while i < n:
        if (
            raw[i] == "="
            and (i == 0 or raw[i - 1] not in "=!<>")
            and (i + 1 < n and raw[i + 1] != "=")
        ):
            start = i + 1
            end = start
            while end < n and raw[end] not in ")\n":
                end += 1
            for k in range(start, end):
                colors[k] = FADE_C
            i = end
        else:
            i += 1

    # 2. Apply token colors on top
    kind_colors = {
        "str": STR_C,
        "bool": BOOL_C,
        "kw": KW_C,
        "func": FUNC_C,
        "float": FLT_C,
        "int": INT_C,
        "op": OP_C,
    }
    for m in TOKEN_RE.finditer(raw):
        c = kind_colors.get(m.lastgroup, BASE)
        for k in range(m.start(), m.end()):
            colors[k] = c

    # 3. Emit contiguous color runs and inject '... ' on line breaks
    out = [f"{BASE}>>> {RESET}"]
    cur_c = None
    buf = []

    def flush():
        if not buf:
            return
        piece = "".join(buf).replace("\n", f"{RESET}\n{BASE}... {cur_c}")
        out.append(f"{cur_c}{piece}{RESET}")
        buf.clear()

    for idx, ch in enumerate(raw):
        c = colors[idx]
        if c != cur_c:
            flush()
            cur_c = c
        buf.append(ch)
    flush()
    return "".join(out)


def is_table_output(text: str) -> bool:
    plain = ANSI_RE.sub("", text)
    lines = [l for l in plain.splitlines() if l.strip()]
    if not lines:
        return False
    if (
        "Empty DataFrame" in plain
        or "dtype:" in plain
        or ("[" in plain and "rows ×" in plain and "columns]" in plain)
    ):
        return True
    multi_col_lines = sum(
        1 for l in lines if len(re.split(r"\s{2,}", l.strip())) >= 2
    )
    return multi_col_lines >= 2


def style_table_7(text: str) -> str:
    lines = text.splitlines(keepends=True)
    header_done = False
    styled = []

    for line in lines:
        nl = "\n" if line.endswith("\n") else ""
        body = line[:-1] if nl else line
        plain = ANSI_RE.sub("", body)

        if not plain.strip():
            styled.append(line)
            continue

        stripped = plain.lstrip()
        if stripped.startswith("[") or stripped.startswith(("Name:", "dtype:")):
            styled.append(line)
            continue

        if stripped.startswith("Columns:"):
            styled.append(f"{ROW_COL_7}{body}{RESET}{nl}")
            header_done = True
            continue

        m = re.match(r"^(\s*)(\S+)(.*)$", body)
        if not m:
            styled.append(line)
            continue

        lead, col1, rest = m.groups()
        col1_plain = ANSI_RE.sub("", col1)
        rest_plain = ANSI_RE.sub("", rest)

        is_series_row = col1_plain.isdigit() and re.match(r"^\s{2,}", rest_plain)

        if not header_done and not is_series_row:
            styled.append(f"{ROW_COL_7}{body}{RESET}{nl}")
            header_done = True
        else:
            styled.append(f"{lead}{ROW_COL_7}{col1}{RESET}{rest}{nl}")

    return "".join(styled)


def split_script_cells(src: str):
    cells = []
    kind = "code"
    lines = []

    for line in src.splitlines():
        tag = line.strip()
        if tag.startswith("# %%"):
            if lines:
                cells.append((kind, "\n".join(lines)))
                lines = []
            kind = "md" if "[markdown]" in tag else "code"
            continue
        lines.append(line)

    if lines:
        cells.append((kind, "\n".join(lines)))
    return cells


def format_md_cell(raw_md: str) -> str:
    out = []
    for line in raw_md.splitlines():
        s = line.lstrip()
        if s.startswith("#"):
            s = s[1:]
            if s.startswith(" "):
                s = s[1:]
        out.append(s)
    return "\n".join(out).strip()


src = open(sys.argv[1]).read()
g = {}

for kind, body in split_script_cells(src):
    if not body.strip():
        continue

    if kind == "md":
        md_text = format_md_cell(body)
        if md_text:
            print(f"{MD_C}{md_text}{RESET}\n")
        continue

    for node in ast.parse(body).body:
        raw = ast.get_source_segment(body, node)
        if raw is None:
            continue

        # Print command, then a newline under the command
        print(render_colored(raw))
        print()

        if isinstance(node, ast.Expr):
            code = compile(ast.Interactive([node]), "x", "single")
        else:
            code = compile(ast.Module([node], []), "x", "exec")

        buf = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = buf
        try:
            exec(code, g)
        finally:
            sys.stdout = old_stdout

        captured = buf.getvalue()
        if captured:
            if is_table_output(captured):
                sys.stdout.write(style_table_7(captured))
                sys.stdout.write("\n" * 4)
            else:
                sys.stdout.write(captured)
                print()

