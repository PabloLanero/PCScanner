To create the enviroment for backend:

```
# Lets call it "PCS"
python -m venv pcs
source ./pcs/bin/activate.fish
pip install requirements.txt
```

To execute de backend with the enviroment created:

```
cd ./backend
source pcs/bin/activate.fish
fastapi dev
```