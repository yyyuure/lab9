from pathlib import Path
from parse_log import process

print(dict(process(Path("extra.log"))))