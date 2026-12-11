import pathlib
root=pathlib.Path.home()/"workspace/opengame-game3-luma"
src=(root/"src/game.html").read_text()
three=(root/"src/three.min.js").read_text()
assert "/*__THREE_INLINE__*/" in src
out=src.replace("/*__THREE_INLINE__*/",three)
(root/"game/index.html").write_text(out)
print("built",len(out))
