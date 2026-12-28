import yaml

with open("contract.yaml") as file:
        contract = yaml.safe_load(file)


def main():
    print("crown:", insurance_pays("crown", 120))
    print("cleaning:", insurance_pays("cleaning", 43.38))


def insurance_pays(name, base_price):
    rule = contract[name]
    total = base_price * rule["percent"] / 100 + rule["extra"]
    state = base_price * 60 / 100
    return round(total - state, 2)


if __name__ == "__main__":
    main()
