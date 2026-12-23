from review import *
from langchain_core.language_models.fake_chat_models import FakeListChatModel
import tempfile
with tempfile.TemporaryDirectory() as d:
    db=d+'/test.db'
    for p in tasks:
        data=dict(project=p,evidence='sample',consent=True)
        assert review(data,FakeListChatModel(responses=['first','verified']),db)=='verified'
        for bad in [dict(consent=False),dict(evidence=' '),dict(evidence='x'*12001),dict(project='unknown')]:
            try: review(data|bad,None,db)
            except ValueError: pass
            else: raise AssertionError
    assert sqlite3.connect(db).execute('select count(*) from runs').fetchone()[0]==13
print('13 workflows and 52 invalid requests passed')
