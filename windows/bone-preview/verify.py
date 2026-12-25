"""Build the optional Windows ZIP from the pinned public archive and tested changed assets."""
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import sys,json,hashlib
def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok):
    if not ok:raise ValueError('Release identity or checksum mismatch')
base,patch,dest=map(Path,sys.argv[1:])
require(sha(base.read_bytes())=='d1ef2b5714af811a7a3e9188e83812d2d2755f67119da6285f654e2930d91ccb')
with ZipFile(base) as old, ZipFile(patch) as diff, ZipFile(dest,'x',ZIP_DEFLATED,compresslevel=6) as out:
    index=json.loads(diff.read('index.json'))
    require(len(index)==len(set(rec[0] for rec in index))==756)
    for i,(name,digest,mode,src,amount,dt,attr) in enumerate(index):
        require(not PurePosixPath(name).is_absolute() and not '..' in PurePosixPath(name).parts and '\\' not in name and ':' not in name)
        if mode=='copy': data=old.read(src)
        elif mode=='update': data=diff.read(str(i))
        elif mode=='bundle': data=diff.read(str(i))+old.read(src)[-amount:]
        elif mode in ('version','assets'):
            data=old.read(src).replace(b'0.2.131',b'0.2.132',1)
            if mode=='assets':data=data[:amount]+diff.read(str(i))
        else:raise ValueError(mode)
        require(sha(data)==digest)
        info=ZipInfo(name,tuple(dt));info.create_system=0;info.external_attr=attr
        out.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=6)
with ZipFile(dest) as final:
    files=json.loads(final.read('SHA256SUMS.json'))
    require(len(files)==755 and set(files)|{'SHA256SUMS.json'}==set(final.namelist()))
    require(json.loads(final.read('desktop.json'))['version']=='0.2.132')
    require(all(sha(final.read(k))==v for k,v in files.items()))
print('All 755 payload files and the build manifest verified.',sha(dest.read_bytes()))

