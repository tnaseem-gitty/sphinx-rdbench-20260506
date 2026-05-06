sphinx-quickstart --project proj --sep --author me --release 1.0 --language en
echo '\n`foo <https://google.com/test.txt#test>`_' >>source/index.rst
make linkcheck
