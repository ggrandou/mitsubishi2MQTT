import subprocess
import shutil

Import("env")

def get_git_version():
    git = shutil.which('git')
    if not git:
        return None
    try:
        ret = subprocess.run(
            [git, 'describe', '--tags', '--always', '--dirty'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        if ret.returncode == 0:
            return ret.stdout.decode('utf-8').strip()
    except Exception as e:
        print('get_git_version: {}'.format(e))
    return None

version = get_git_version()
if version:
    # Use CPPDEFINES (SCons-native, cross-platform) to pass a C string literal.
    # '\\"...\\"' produces -DGIT_VERSION=\"...\" which the compiler reads as "..."
    env.Append(CPPDEFINES=[('GIT_VERSION', '\\"' + version + '\\"')])
