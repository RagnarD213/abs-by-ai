"""Claude Code hooks for automated video work. Manual editor sessions stay available."""
import hashlib,json,os,re,subprocess,sys,time
from pathlib import Path

def block(data,argv):
    cwd=Path(data.get('cwd') or os.getcwd()).resolve()
    prompt=data.get('prompt','')
    project=('Abs By AI' in cwd.parts or '_edit_work' in cwd.parts or
             (cwd/'VIDEO-RULES.md').exists() or (cwd/'checks.md').exists() or
             re.search(r'(?i)\b(xreview|ra-reviewer|frame-reviewer|video review|review (?:the |this )?(?:film|video|footage)|blind packet)\b',prompt))
    if data.get('tool_name') in ('Agent','Task'):
        spec=data.get('tool_input',{})
        return bool(project or spec.get('subagent_type') in ('ra-reviewer','frame-reviewer'))
    if data.get('hook_event_name')!='UserPromptSubmit':
        return False
    # Check the actual requested model before considering any packet,
    # including a mismatched or stale Opus permit.
    automated=re.search(r'(?:^|\s)(?:-p|--print|--agent)(?:\s|=|$)',argv)
    if automated and re.search(r'(?:^|\s)--model(?:\s+|=)["\']?(?:claude-)?fable',argv,re.I):
        return True
    if os.getenv('ABS_REVIEW_PACKET')==str(cwd):
        try:
            permit=cwd/'.launch.json'
            proof=json.loads(permit.read_text())
            if (proof['expires']>=time.time() and proof['prompt']==hashlib.sha256(prompt.encode()).hexdigest()
                and proof['model'] in ('opus','fable') and 'ra-reviewer' in argv):
                if proof['model']=='fable':
                    # Owner suspended all standing Fable review permissions on Dec. 18.
                    # A later explicit request must be recorded for the exact export
                    # by its dispatcher; generic launch permits never grant Fable.
                    return True
                from conservation import ALL_OPUS_AT, DUET_ONLY_AT, categories, main_film, now
                if DUET_ONLY_AT<=now()<ALL_OPUS_AT and (
                    categories.identity(proof.get('job',''),proof.get('source'))!='SRM-JV-R5'
                    or main_film(proof.get('job',''),proof.get('kind',''))!='SRM-JV-R5'
                    or not proof.get('source') or not Path(proof['source']).is_file()):
                    return True
                permit.unlink()
                return False
        except (OSError,KeyError,ValueError,TypeError,ImportError):
            pass
        return True
    if re.search(r'\b(?:ra|frame)-reviewer\b',argv):
        return True
    return bool(project and automated and not os.getenv('ABS_QUEUE_EDITOR'))

if __name__=='__main__':
    data=json.load(sys.stdin)
    pid=os.getppid()
    argv=''
    for _ in range(4):
        line=subprocess.check_output(['ps','-ww','-p',str(pid),'-o','ppid=,command='],text=True).strip()
        if not line:break
        pid,argv=line.split(None,1)
        if re.search(r'(?:^|/)claude(?: |$)',argv) or pid=='1':break
    if block(data,argv):
        print('Use xreview for video review and Codex or Gemini for routine work. No automatic Claude agents or tests.',file=sys.stderr)
        sys.exit(2)
