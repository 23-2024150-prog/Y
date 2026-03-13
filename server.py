from flask import Flask, request, jsonify

app = Flask(__name__)

board = [['' for _ in range(8)] for _ in range(8)]
current_player = 'X'

@app.route('/move', methods=['POST'])
def make_move():
    global current_player
    data = request.json
    x, y = data.get('x'), data.get('y')
    # Assume move is valid for demo purposes
    board[x][y] = current_player
    current_player = 'O' if current_player == 'X' else 'X'
    return jsonify({'board': board})

@app.route('/reset', methods=['POST'])
def reset_game():
    global board, current_player
    board = [['' for _ in range(8)] for _ in range(8)]
    current_player = 'X'
    return jsonify({'board': board})

if __name__ == '__main__':
    app.run(debug=True)