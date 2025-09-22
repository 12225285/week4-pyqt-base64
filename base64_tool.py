import base64
from pathlib import Path

def file_to_base64(in_path: str) -> str:
    p = Path(in_path)
    data = p.read_bytes()                 # 二进制读取
    b64 = base64.b64encode(data).decode("ascii")
    return b64

def base64_to_file(b64_str: str, out_path: str) -> None:
    data = base64.b64decode(b64_str.encode("ascii"))
    Path(out_path).write_bytes(data)      # 二进制写回
