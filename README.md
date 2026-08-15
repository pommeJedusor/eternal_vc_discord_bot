## required permissions
- View Channels
- Connect

## setup
```bash
# creates virtual env
python3 -m venv .venv
# activate virtual env
source ./.venv/bin/activate
# install dependencies
pip install -r requirements.txt
# add env variables
echo "TOKEN=DISCORD_BOT_TOKEN" > .env
echo "CHANNEL_ID=CHANNEL_ID" >> .env
# run program
python main.py
```
