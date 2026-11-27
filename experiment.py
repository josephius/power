import matplotlib.pyplot as plt
import power

def experiment(cooperators, aggressors):
    power.strategies = ['avenger', 'opportunist']
    power.starting_numbers = {'avenger': cooperators, 'opportunist': aggressors}
    surviving_cooperators = 0
    surviving_aggressors = 0
    for x in range(20):
        game = power.Game()
        for round in range(200):
            game.play_round()
        surviving_strategies, strategy_counts, strategy_points = game.score()
        if 'avenger' in surviving_strategies:
            surviving_cooperators += strategy_counts['avenger']
        if 'opportunist' in surviving_strategies:
            surviving_aggressors += strategy_counts['opportunist']
    surviving_cooperators /= 20
    surviving_aggressors /= 20
    return surviving_cooperators, surviving_aggressors

def main():
    power.aggressor_tag = True
    power.alliances = False
    cooperators = []
    aggressors = []
    numbers = list(range(0, 110, 10))
    x_axis = []
    for i in numbers:
        c, a = experiment(i, 100 - i)
        if c > 0:
            cooperators.append(c / i)
        else:
            cooperators.append(0)
        if 100 - i > 0:
            aggressors.append(a / (100 - i))
        else:
            aggressors.append(0)
        x_axis.append(i / 100)
    plt.plot(x_axis, cooperators, 'bo', x_axis, aggressors, 'rs')
    plt.title("Cooperators vs Aggressors Survival Rate (w/ Aggressor Tag)")
    plt.xlabel("Ratio of Cooperators to Aggressors")
    plt.ylabel("Ratio of Survivors")
    plt.show()

if __name__ == "__main__":
    main()
    