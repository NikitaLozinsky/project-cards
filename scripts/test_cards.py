"""Exercise the documented example without any host project."""
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

script = Path(__file__).resolve().with_name("cards.py")
skill = (script.parent.parent / "SKILL.md").read_text(encoding="utf8")
row, card = re.findall(r"```markdown\n(.*?)\n```", skill, re.S)[:2]


def run(action, error=""):
    result = subprocess.run([sys.executable, "-X", "utf8", str(script), action, str(root)],
                            capture_output=True, encoding="utf8", cwd=root)
    if error:
        assert result.returncode and error in result.stderr, result
    else:
        assert result.returncode == 0, result


with TemporaryDirectory() as tmp:
    root = Path(tmp) / "Новый проект"
    root.mkdir()
    run("init")
    run("init", "Уже есть данные")
    tasks = root / "tasks"
    stage = root / "stages/13-quality.md"
    stage.write_text("# 13. Диагностика проекта\n"+row.replace("13.1.4","13.1.3")+"\n"+row+"\n", encoding="utf8")
    first = tasks / "13.1.3.md"
    second = tasks / "13.1.4.md"
    body = re.sub(r"(?m)^\*\*(Зависимости|Следующие карточки)\*\* — .*", r"**\1** — Нет", card)
    base = body.replace("13.1.4","13.1.3")
    first.write_text(base, encoding="utf8")
    second.write_text(body.replace("Зависимости** — Нет","Зависимости** — [13.1.3](13.1.3.md)"), encoding="utf8")
    run("check", "Требуется refresh")
    run("refresh")
    run("check")
    assert "Ждёт зависимостей" in second.read_text(encoding="utf8")
    assert "[13.1.4](13.1.4.md)" in first.read_text(encoding="utf8")
    graph = tasks / "graph/graph.json"
    graph.unlink()
    run("graph")
    assert json.loads(graph.read_text(encoding="utf8"))["edges"] == [
        dict(source="13.1.4",target="13.1.3",relation="depends_on")]
    first.write_text(base.replace("Зависимости** — Нет","Зависимости** — [13.1.4](13.1.4.md)"), encoding="utf8")
    run("refresh", "Цикл")
    first.write_text(base.replace("Можно начинать","Выполнена"),encoding="utf8")
    run("refresh")
    run("check")
    assert "🟢" in (tasks/"README.md").read_text(encoding="utf8")
    assert "Можно начинать" in second.read_text(encoding="utf8")
    assert "- [x] 13.1.3" in stage.read_text(encoding="utf8")
    index = tasks / "README.md"
    index.write_text("Ручной реестр",encoding="utf8")
    run("refresh","Чужой файл")
    assert index.read_text(encoding="utf8") == "Ручной реестр"
print("PASS init, refresh, check, graph, dependency cycle, unlock, reverse links and overwrite protection")
