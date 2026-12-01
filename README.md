*This activity has been created as part of the 42 curriculum by mkim1 and kael-att*


# pacman

Download pygame
python3 -m pip show pygame
python3 -m pip install pygame

Download MazeGenerator
find ~ -type f -name "*.whl"
copy first line
python3 -m pip install /home/ex.mkim1/ex.Downloads/mazegenerator-00001/mazegenerator-2.1.0-py3-none-any.whl
python3 -c "from mazegenerator import MazeGenerator; print('Maze Generator OK')"

Pac_Man/
│
├── pac-man.py
├── maze_generator.py
├── pacgum.py
├── player.py
├── ghost.py
├── import_image.py
├── config.json
│
├── image/
│   │
│   **
│   └── images*
├── assets/
│   ├── pacman/
│   └── ghosts/
│
└── README.md
