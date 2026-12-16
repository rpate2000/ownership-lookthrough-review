import json
from pathlib import Path
from audit import edges
Path(__file__).with_name('sample.js').write_text('const DATA='+json.dumps([[edges(o,p) for p in range(20)] for o in range(24)],separators=(',',':'))+';')
