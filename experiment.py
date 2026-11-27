import matplotlib.pyplot as plt
import power

def experiment(cooperators, aggressors):
    power.strategies = ['avenger', 'opportunist']
    power.starting_numbers = {'avenger': cooperators, 'opportunist': aggressors}
    surviving_cooperators = 0
    surviving_aggressors = 0
    for x in range(10):
        game = power.Game()
        for round in range(200):
            game.play_round()
        surviving_strategies, strategy_counts, strategy_points = game.score()
        if 'avenger' in surviving_strategies:
            surviving_cooperators += strategy_counts['avenger']
        if 'opportunist' in surviving_strategies:
            surviving_aggressors += strategy_counts['opportunist']
    surviving_cooperators /= 10
    surviving_aggressors /= 10
    return surviving_cooperators, surviving_aggressors

def main():
    power.aggressor_tag = True
    power.alliances = False
    cooperators = []
    aggressors = []
    x_axis = list(range(0, 110, 10))
    for i in x_axis:
        c, a = experiment(i, 100 - i)
        cooperators.append(c)
        aggressors.append(a)
    plt.plot(x_axis, cooperators, 'bo', x_axis, aggressors, 'rs')
    plt.title("Cooperators vs Aggressors Survival Rate")
    plt.xlabel("Ratio")
    plt.ylabel("Survivors")
    plt.show()

if __name__ == "__main__":
    main()
    