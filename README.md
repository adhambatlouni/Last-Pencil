# ✏️ Last Pencil

A simple Python command-line game where a player competes against a bot in a pencil-taking strategy game.

Players take turns removing 1, 2, or 3 pencils from the table. The player who takes the last pencil loses. The bot follows a winning strategy whenever possible, making the game more challenging.

---

## 🎮 How the Game Works

1. Enter the number of pencils to use.
2. Choose who goes first: `John` or `Jack`.
3. `John` is the human player.
4. `Jack` is the bot.
5. Each player removes 1, 2, or 3 pencils per turn.
6. The player who takes the last pencil loses.

---

## 🤖 Bot Strategy

The bot uses a winning strategy based on the number of pencils left.

The losing positions are:

```text
1, 5, 9, 13, 17, ...