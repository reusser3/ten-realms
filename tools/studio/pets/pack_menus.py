"""Puts the menus that look_pictures/menus.js took out of the game into page/data, one file per realm.
   python3 pack_menus.py <folder with menu-0.json ... menu-9.json>"""
import os, shutil, sys
KEYS = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea']
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page', 'data')
os.makedirs(out, exist_ok=True)
for i, k in enumerate(KEYS):
    shutil.copyfile(os.path.join(sys.argv[1], f'menu-{i}.json'), os.path.join(out, f'menu-{k}.json'))
    print(k, os.path.getsize(os.path.join(out, f'menu-{k}.json')) // 1024, 'KB')
