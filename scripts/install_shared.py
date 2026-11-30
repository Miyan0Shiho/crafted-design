#!/usr/bin/env python3
"""Link the shared adapters listed in group.json without copying or overwriting existing skills."""
import argparse,json
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest',type=Path,default=Path.home()/'.agents/skills')
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]/'plugin'
    members=json.loads((root/'group.json').read_text())['members']
    dest=args.dest.expanduser().absolute();planned=[];conflicts=[]
    for member in members:
        name=member['shared'];source=root/'adapters'/name;target=dest/name
        if not(source/'SKILL.md').is_file():raise SystemExit(f'Missing adapter: {source}')
        if target.is_symlink() and target.resolve()==source.resolve():continue
        if target.exists() or target.is_symlink():conflicts.append(str(target))
        else:planned.append((target,source))
    if conflicts:raise SystemExit('Existing paths were left unchanged:\n'+'\n'.join(conflicts))
    for target,source in planned:print(f'{target} -> {source}')
    if args.dry_run:
        print(f'Dry run: {len(planned)} links would be created.');return
    dest.mkdir(parents=True,exist_ok=True)
    for target,source in planned:target.symlink_to(source,target_is_directory=True)
    print(f'Created {len(planned)} links; {len(members)-len(planned)} already matched.')

if __name__=='__main__':main()
