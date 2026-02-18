from flask import Flask, render_template, jsonify, request
from logic import generate_puzzle, solve_grid

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate')
def api_generate():
    difficulty = request.args.get('difficulty', 'easy')
    puzzle, solution = generate_puzzle(difficulty)
    return jsonify({'puzzle': puzzle, 'solution': solution})

@app.route('/api/solve', methods=['POST'])
def api_solve():
    data = request.get_json() or {}
    grid = data.get('grid')
    if not grid:
        return jsonify({'error': 'no grid provided'}), 400
    grid_copy = [list(map(int, row)) for row in grid]
    ok = solve_grid(grid_copy)
    if not ok:
        return jsonify({'error': 'cannot solve'}), 400
    return jsonify({'solution': grid_copy})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
