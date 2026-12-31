#!/usr/bin/env python3
"""从 mint 仓库的 CaseEnding.php 导出语尾表与连音表，固定版本。
用法：python3 export_case_ending.py [mint 仓库路径]
输出：case_ending.tsv（词干尾 变化尾 词性 语法 可信度）、case_union.tsv（前 后 结果）"""
import re,sys,subprocess,os
M=sys.argv[1] if len(sys.argv)>1 else '/home/ubuntu/workspace/mint'
P=M+'/api-v13/app/Tools/CaseEnding.php'
php=open(P,encoding='utf-8').read()
endpart,unionpart=php.split('public $union')
E_=re.findall(r"\['([^']*)',\s*'([^']*)',\s*'([^']*)',\s*'([^']*)',\s*([\d.]+)\]",endpart)
U=re.findall(r"\['([^']*)',\s*'([^']*)',\s*'([^']*)'\]",unionpart)
rev=subprocess.run(['git','-C',M,'log','-1','--format=%H %ci','--','api-v13/app/Tools/CaseEnding.php'],capture_output=True,text=True).stdout.strip()
D=os.path.dirname(os.path.abspath(__file__))
with open(D+'/case_ending.tsv','w',encoding='utf-8') as f:
    f.write(f'# 来源 mint {rev} api-v13/app/Tools/CaseEnding.php $ending\n')
    for r in E_: f.write('\t'.join(r)+'\n')
with open(D+'/case_union.tsv','w',encoding='utf-8') as f:
    f.write(f'# 来源 mint {rev} api-v13/app/Tools/CaseEnding.php $union\n')
    for r in U: f.write('\t'.join(r)+'\n')
print(len(E_),'endings',len(U),'unions',rev)
