
# regen python bindings:

cd ../TauP &&  ./gradlew iD genPythonBindings && mv build/python/*.py ../taup_python/src/taup/.

# Build/publish

Hints on publish:
https://packaging.python.org/en/latest/tutorials/packaging-projects/

```
# may need to install into uv .venv via:
uv pip install -e .

# make sure no extra files as anything in dir that is not gitignore will be
# in distribution
git status

uv version 3.2.2
uv build
uv run pytest

# sphinx docs
# update release/version in docs/source/conf.py

# to rebuild requirements.txt
pip install pip-tools
rm requirements.txt && pip-compile

cd docs/source ; pip install -r requirements.txt; cd ../..
cd docs ; make html && open build/html/index.html ; cd ..
git status
uv publish --token <token>
```

# Zenodo
edit version and related works for TauP doi

# regen __all__ for dataclasses
cd src/taup/dataclass
grep class *  | grep -v dataclass | grep -v classm | awk '{ print "\42" $2 "\42" "\," }'
