"""Bundle the existing maze assets for local, single-file classroom use."""
from pathlib import Path
import base64
import json

root = Path(__file__).resolve().parent

def data_url(name):
    mime = "jpeg" if name.endswith(".jpg") else "png"
    data = base64.b64encode((root / name).read_bytes()).decode("ascii")
    return "data:image/" + mime + ";base64," + data

page = (root / "index.html").read_text(encoding="utf-8")
for name in ["pencil.png", "img/previews.jpg"]:
    page = page.replace("url('" + name + "')", "url('" + data_url(name) + "')")
boards = [data_url(f"img/maze{i}.png") for i in range(1, 15)]
source = "image.src = 'img/maze' + (index+1) + '.png';"
if page.count(source) != 1:
    raise ValueError("Check the board loader before rebuilding")
page = page.replace(source, "image.src = embeddedBoards[index];")
page = page.replace("loadMaze(0);", "const embeddedBoards = " + json.dumps(boards) + ";\nloadMaze(0);")
output = root / "Amazing-Maze-Offline.html"
output.write_text(page, encoding="utf-8")
print(output)
