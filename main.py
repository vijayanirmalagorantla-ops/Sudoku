
import random

# World Monopoly

Places = ['Australia', 'Mexico', 'Brazil', 'USA', 'China',
          'India', 'Canada', 'Indonesia', 'France', 'Spain',
          'Colombia', 'Japan', 'Italy', 'Argentina', 'Portugal',
          'Norway', 'UK', 'Switzerland', 'South Africa', 'Greece']

Credits = [200, 200, 150, 210, 200, 210, 190, 170, 200, 200,
           160, 200, 200, 190, 200, 200, 210, 190, 190, 190]

Owners = [None] * len(Places)

Names = []
Money = []

# Add players
players = int(input("How many players? (2-4): "))

for i in range(players):
    name = input("Enter player name: ")
    Names.append(name)
    Money.append(1500)

# Game rounds
for round in range(10):

    print("\nROUND", round + 1)

    for i in range(players):

        print("\n", Names[i], "'s turn")
        print("Money:", Money[i])

        input("Press Enter to roll dice")

        dice = random.randint(1, 6)
        print("You rolled:", dice)

        position = (round + dice + i) % len(Places)

        print("You landed on:", Places[position])

        # Buy country
        if Owners[position] == None:

            print("Price:", Credits[position])

            choice = input("Do you want to buy? (yes/no): ")

            if choice == "yes" and Money[i] >= Credits[position]:

                Money[i] -= Credits[position]
                Owners[position] = Names[i]

                print("Congratulations! Country purchased!")

        # Pay rent
        elif Owners[position] != Names[i]:

            rent = Credits[position] // 5

            print("Country owned by:", Owners[position])
            print("Rent:", rent)

            Money[i] -= rent

            for j in range(players):
                if Names[j] == Owners[position]:
                    Money[j] += rent

        # Random bonus
        if random.randint(1, 3) == 1:
            bonus = 100
            Money[i] += bonus
            print("Lucky bonus! You received 100 credits!")

# Final results
print("\n===== GAME OVER =====")

for i in range(players):
    print(Names[i], "has", Money[i], "credits")

winner = Money.index(max(Money))

print("\nWINNER:", Names[winner])











