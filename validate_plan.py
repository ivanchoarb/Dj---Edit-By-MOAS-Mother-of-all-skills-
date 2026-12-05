"""Basic MMP timing validation; not a renderer. Python 3 standard library."""
import json,sys,math

def validate(p):
    assert p['version']=='1.0','version'
    sources={s['id']:s['duration'] for s in p['sources']}
    assert sources and len(sources)==len(p['sources']),'source IDs'
    assert all(math.isfinite(v) and v>0 for v in sources.values()),'source duration'
    m=p['markers']; assert 0<=m['intro_end']<=m['outro_start']<=m['end'] and m['end']>0,'markers'
    if 'clean_start' in m: assert m['outro_start']<=m['clean_start']<m['end'],'clean window'
    assert p['clips'],'empty clips'
    for c in p['clips']:
        assert c['track'] and 0<=c['in']<c['out']<=sources[c['source']],'source bounds'
        length=c['out']-c['in']; assert 0<=c['at'] and c['at']+length<=m['end']+1e-6,'destination bounds (unwarped clips only)'
        assert 0<=c.get('fade_in',0)<=length and 0<=c.get('fade_out',0)<=length,'fade bounds'
    return True
if __name__=='__main__':
    try:
        validate(json.load(open(sys.argv[1]))); print('PASS: basic timing checks')
    except (AssertionError,KeyError,TypeError,ValueError,IndexError,OSError) as e:
        print('FAIL:',e); sys.exit(1)
