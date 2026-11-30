#!/usr/bin/env python3
"""Check the tracked package, not UI behavior or Agent effectiveness."""
from pathlib import Path
import json,re,subprocess
from urllib.parse import unquote

def main():
    root=Path(__file__).resolve().parents[1]
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=root).decode().split('\0')
    tracked={x for x in names if x};assert tracked,'Package is empty.'
    assert not any('assets/corpus/' in x or x.endswith('/timehelm.md') for x in tracked),'Local material entered the public package'
    assert (root/'LICENSE').read_bytes()==(root/'plugin/LICENSE').read_bytes()
    manifest=json.loads((root/'plugin/.codex-plugin/plugin.json').read_text())
    group=json.loads((root/'plugin/group.json').read_text());members=group['members']
    assert len({m['codex'] for m in members})==len(members)
    assert len({m['shared'] for m in members})==len(members)
    for m in members:
        for area,name in [('skills',m['codex'].split(':',1)[1]),('adapters',m['shared'])]:
            assert (root/'plugin'/area/name/'SKILL.md').is_file(),(area,name)
    marketplace=json.loads((root/'.agents/plugins/marketplace.json').read_text())
    assert marketplace['plugins'][0]['source']['path']=='./plugin'
    entries=0;links=0;broken=[]
    for name in tracked:
        p=root/name
        if p.is_symlink():
            assert p.exists(),f'Broken link: {name}'
            continue
        if not name.endswith('.md'):continue
        text=p.read_text()
        assert '/Users/' not in text and '/home/' not in text,f'Local absolute path: {name}'
        if name.endswith('/SKILL.md'):
            assert text.startswith('---\n') and re.search(r'^name: [a-z0-9-]+$',text,re.M),name
            assert re.search(r'^description: .+',text,re.M),name
            entries+=1
        for target in re.findall(r'\]\(([^)]+)\)',text):
            if re.match(r'^(?:https?://|mailto:|#)',target):continue
            dest=unquote(target.split('#',1)[0]);links+=1
            if not dest:continue
            q=(p.parent/dest).resolve()
            try:relative=q.relative_to(root).as_posix()
            except ValueError:broken.append((name,target));continue
            if relative not in tracked and not any(x.startswith(relative+'/') for x in tracked):broken.append((name,target))
    assert entries==2*len(members),entries
    assert not broken,broken
    print(json.dumps({'package_valid':True,'version':manifest['version'],'tracked_files':len(tracked),'entry_files':entries,'relative_links':links,'ui_or_agent_behavior_tested':False},ensure_ascii=False))

if __name__=='__main__':main()
