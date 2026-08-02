from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# Temporary league data
players = {}
matches = []


@app.route("/", methods=["GET"])
def home():
    return "EFootball WhatsApp League Bot is running!"


@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming = request.values.get("Body", "").strip()
    sender = request.values.get("From", "")
    media_count = int(request.values.get("NumMedia", "0"))

    response = MessagingResponse()
    message = response.message()

    text = incoming.lower()

    # JOIN command
    if text == "join":
        if sender not in players:
            players[sender] = {
                "name": f"Player {len(players) + 1}",
                "played": 0,
                "won": 0,
                "drawn": 0,
                "lost": 0,
                "gf": 0,
                "ga": 0,
                "points": 0
            }

        message.body(
            "✅ You have joined the eFootball League!\n\n"
            "Send your name like:\n"
            "NAME Gilbert\n\n"
            "Send TABLE to see the league table."
        )

    # NAME command
    elif text.startswith("name "):
        name = incoming[5:].strip()

        if sender not in players:
            players[sender] = {
                "name": name,
                "played": 0,
                "won": 0,
                "drawn": 0,
                "lost": 0,
                "gf": 0,
                "ga": 0,
                "points": 0
            }
        else:
            players[sender]["name"] = name

        message.body(f"✅ Your league name is now: {name}")

    # TABLE command
    elif text == "table":
        if not players:
            message.body("📊 No players have joined yet.")
        else:
            table = sorted(
                players.values(),
                key=lambda p: p["points"],
                reverse=True
            )

            result = "🏆 EFOOTBALL LEAGUE TABLE\n\n"

            for position, player in enumerate(table, 1):
                result += (
                    f"{position}. {player['name']} — "
                    f"{player['points']} pts | "
                    f"P{player['played']} W{player['won']} "
                    f"D{player['drawn']} L{player['lost']}\n"
                )

            message.body(result)

    # Screenshot received
    elif media_count > 0:
        media_url = request.values.get("MediaUrl0")

        message.body(
            "📸 RESULT SCREENSHOT RECEIVED!\n\n"
            "The screenshot has been received. "
            "Our result-analysis system will process it."
        )

        print("Screenshot URL:", media_url)

    # HELP command
    elif text == "help":
        message.body(
            "🤖 EFOOTBALL LEAGUE BOT\n\n"
            "JOIN - Join the league\n"
            "NAME YourName - Set your name\n"
            "TABLE - View standings\n"
            "Send a match screenshot - Submit your result"
        )

    else:
        message.body(
            "🤖 I didn't understand that.\n\n"
            "Send HELP to see available commands."
        )

    return str(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
