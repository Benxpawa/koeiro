import os

# Use real Qt widgets without displaying windows or requiring audio hardware.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
# These tests assert on the source strings. Run them untranslated: with the Chinese
# table on, every expected message would need a second copy.
os.environ.setdefault("KOEIRO_UI_LANG", "ja")
