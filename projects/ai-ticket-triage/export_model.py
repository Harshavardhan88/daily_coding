"""Export the versioned practice-project model for dependency-free browser use."""
import json
from pathlib import Path
from app import model
v, c = model.steps[0][1], model.steps[1][1]
result = dict(labels=list(c.classes_), vocab={k:int(x) for k,x in v.vocabulary_.items()}, idf=v.idf_.tolist(), weights=c.coef_.tolist(), bias=c.intercept_.tolist(), threshold=.55)
Path('web/model.mjs').write_text('export default '+json.dumps(result,separators=(',',':'))+';\n')
