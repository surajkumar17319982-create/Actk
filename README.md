# Telegram Join-Gate Bot (Railway)

Yeh bot `@ddos_games` group membership check karke commands unlock karta hai. Ismein koi real attack, flood, bypass, reflection/amplification ya network traffic feature nahi hai. `/demo` sirf spasht roop se labeled text simulation dikhata hai.

## Zaroori setup

1. Telegram par `@BotFather` se bot banayein aur token lein. Token ko public chat, source code, ya README mein share na karein.
2. Bot ko `@ddos_games` group mein add karke **admin** banayein. Membership verify karne ke liye bot ko group member list dekh paana zaroori hai.
3. Railway mein is folder ka GitHub repo deploy karein (ya project files upload karein).
4. Railway → Service → Variables mein `BOT_TOKEN` ko BotFather token se set karein. `GROUP_USERNAME` default `@ddos_games` hai; `GROUP_LINK` default `https://t.me/ddos_games` hai. Public group ka username badle to dono variables update karein.
5. Railway service ko deploy/redeploy karein. Worker `python bot.py` command se polling shuru karega. Ek hi running replica rakhein.
6. Telegram mein bot ko `/start` karein, group join karein aur **I joined — verify** dabayein.

## Commands

- `/start` — membership gate aur welcome
- `/help` — safe command guide
- `/status` — process uptime
- `/demo` — network request bheje bina simulated output

## Troubleshooting

- Verification fail ho to bot ko group mein admin banayein; `GROUP_USERNAME` mein `@ddos_games` bilkul sahi hona chahiye.
- Token ko sirf Railway Variables mein rakhein. Token leak ho jaaye to BotFather mein revoke karke naya token set karein.
- Railway logs mein startup ya Telegram API errors dekhein. Polling ke liye persistent web server/port ki zaroorat nahi.
