import os, shutil
src = 'workspace/for_expert/37_three_proofs - answer.md'
dst = 'workspace/for_expert/archive/37_three_proofs-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('37 号答复已归档')
