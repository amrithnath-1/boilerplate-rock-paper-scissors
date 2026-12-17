# Rock Paper Scissors player.
# Idea: keep one "model" for each kind of opponent. Each turn, every model
# guesses the opponent's next move. We trust the model that has been right
# most often recently, and play the move that beats its guess.

# BEATS[x] is the move that beats x
BEATS = {"R": "P", "P": "S", "S": "R"}


def predict_quincy(opponent_history):
    """Quincy repeats a fixed pattern of 5 moves."""
    if len(opponent_history) >= 5:
        return opponent_history[-5]
    return "R"


def predict_kris(my_history):
    """Kris plays whatever beats my last move."""
    last = my_history[-1] if my_history else "R"
    return BEATS[last]


def predict_mrugesh(my_history):
    """Mrugesh beats the move I played most in my last 10 turns."""
    last_ten = ([""] + my_history)[-10:]
    most_frequent = max(set(last_ten), key=last_ten.count)
    if most_frequent == "":
        most_frequent = "S"
    return BEATS[most_frequent]


def predict_abbey(my_history):
    """Abbey guesses my next move from the pairs of moves I have made."""
    history = ["R"] + my_history
    pairs = list(zip(history, history[1:]))
    last = history[-1]
    # On a tie, max() keeps the first option, in the order R, P, S
    my_likely_move = max("RPS", key=lambda move: pairs.count((last, move)))
    return BEATS[my_likely_move]


def player(prev_play, opponent_history=[], my_history=[], predictions=[]):
    # An empty prev_play means a new match, so forget the old one
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        predictions.clear()
    else:
        opponent_history.append(prev_play)

    guesses = {
        "quincy": predict_quincy(opponent_history),
        "kris": predict_kris(my_history),
        "mrugesh": predict_mrugesh(my_history),
        "abbey": predict_abbey(my_history),
    }

    # Score each model on how many of the last 20 moves it got right
    recent = list(zip(predictions[-20:], opponent_history[-20:]))
    scores = {
        name: sum(past[name] == actual for past, actual in recent)
        for name in guesses
    }
    best = max(scores, key=scores.get)

    predictions.append(guesses)
    move = BEATS[guesses[best]]
    my_history.append(move)
    return move
