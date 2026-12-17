# phorest-techtest-BarryCarmody
A command-line fruit machine written in Python using OOP.

Slots spin, the result is matched to a combo, and winnings are paid from a pot. If the pot can't cover a win, the shortfall is made up in free spins.

## Requirements

- Python 3.9 or newer **or**
- Docker Desktop (see [Running with Docker](#running-with-docker))

No third-party packages are required

## Getting Started
```bash
git clone https://github.com/BarryCarmody/phorest-techtest-BarryCarmody.git
cd phorest-techtest-BarryCarmody
```

## Running with Python
```bash
python src/fruit_machine/__main__.py
```

### Options

| Option | Default | Description |
| --- | --- | --- |
| `--slots` | `4` | Number of slots in fruit machine (minimum 3) |
| `--colours` | `Black White Green Yellow` | Possible colours for slots (minimum 2, no duplicates) |
| `--k` | `2` | Required consecutive slots of same colour for Small Prize (minimum 2) |

Example
```bash
python src/fruit_machine/__main__.py --slots 5 --colours Red Pink Green Blue Gold --k 3
```

## Running with Docker

### Build the Image
```bash
docker build -t fruit-machine .
```

## 2. Run it

**PowerShell:**

```powershell
docker run -it --rm -v "${PWD}/logs:/app/logs" fruit-machine
```

**Command Prompt:** replace `${PWD}` with `%cd%`.
**macOS and Linux:** use `$(pwd)` in place of `${PWD}`.

`-it` is needed because the game reads input. The `-v` option writes the log file to the `logs/` folder in your project.

### 3. Run with options

Put the full command after the image name:

```powershell
docker run -it --rm -v "${PWD}/logs:/app/logs" fruit-machine python __main__.py --slots 5 --colours Red Pink Green Blue Gold
```

## Tests

**Python:**
```bash
python -m unittest discover -s src/fruit_machine/tests/unit -t src/fruit_machine -v
```

**Docker:**

```bash
docker run --rm fruit-machine python -m unittest discover -s tests/unit -t . -v
```

Tests also run on every push through GitHub Actions (`.github/workflows/test.yml`), including a Docker build.

## Logs

Each run writes to a log file:

- **Docker:** `logs/fruit_machine.log` in the project root
- **Python:** `src/fruit_machine/logs/fruit_machine.log` 


# Design

## Part 1 - Core game logic

The initial task was design a simple slot machine with four slots that only detects jackpots. My design included:
- `Slot` class that randomly select their own colour independently from a list
- `FruitMachine` that houses `Slot`s and calls the spin. Taking the output and determining whether the jackpot is hit. 

At this point I wrote some initial tests to ensure classes worked as intended. Also implemented GitHub Actions testing to ensure code that fails these tests does not get pushed to the main branch.

### Decisions

- I decided to have the check for a jackpot inside the `FruitMachine` at this early stage as it was a short check. I knew this would likely need to be extracted into a seperate class once the combinations to check became more varied.
- I decided that each slot should be a seperate object for easier extensibility and to ensure the random selection of colour is independent.
- The `spin()` function for now only returns a boolean for whether their is a jackpot. This was done as this was the only information needed as the result at this stage. The plan was to modify this when called for.

### AI Usage

Before writing the code for my design, I laid out my design for Claude to ensure this was a clean design that allowed for extensibility. It confirmed my design was a solid starting point. It suggested the jackpot evaluation to a seperate class, which I decided to hold off on initially.

## Part 2 - Payouts and Prizing

The task was extended to add in more combinations than winning, and to a payout mechanism to the machine. Additions to the design at this stage include:
- `RewardEvaluator` class, this removes the responsibility of analyising the slot results and determining the outcome from the `FruitMachine` class.
- `Combo` class, an abstract class that allows for subclasses to be designed for different payout combinations. It identifies whether the slots meet the combination criteria and holds the `PayoutMethod` related to that combination.
- `PayoutMethod` class, an abstract class that allows for subclasses to define how much should be paid out given the current conditions.
- `Pot` class, this keeps track of the balance in the machine and any free spins owed.

Tests were added to test the following:
- `Combo` subclasses correctly identify combos
- `RewardEvaluator` returns the correct `Combo` 
- `PayoutMethod` subclasses are calculating the correct payout amount
- `Pot` correctly uses free spins
- `Pot` pays out correctly


### Decisions
- `Combo` and `RewardEvaluator` were designed so that new combos could easily be added and the priority order of combos could easilt be changed between machines.
- I decided there should be one class to manage the final aspect for a machine. It holds the `balance`, `cost_to_play` and `free_spins`, keeping all the financial aspects prevents differences across classes.
- `balance` and `cost_to_play` are stored as integers (representing cents rather than euros) to prevent floating-point precision errors.
- When the machine is due to pay out a fraction of a cent, the `PercentagePayout` will round done the amount to payout. As I believe these machines would be designed to favour the house.
- Similarly if a payout is due that exceeds the balance of the machine. The user may not receive the full balance of the machine. The amount due will be subsidised by free spins. The total amount of the free spin value and the cash will equal the payment amount, potential leaving a balance in the machine of less than the value of a free spin. This favours the house by not giving a free spin for less than it's value.
- `SpinResult` and `Payout` dataclasses were created to return information from functions, giving a cleaner design than returning multiple objects.
- `Miss` subclass of `Combo` was included to handle all cases where no winning combinations is hit. This prevents the need for special case handling for a `None` output.

### AI Usage
I again prompted Claude with my design plan for this section. Similarly it said the design was good. It suggested storing all the money as integers and creating dataclasses for passing variables, both points which I took on board and implemented. It also suggested adding checks for invalid input valeus for `balance` and `cost_to_play`, as there is currently no way to pass values into these variables, I decided to exclude these for now, to prevent clutter in the codebase. If a method for user input to these values is added these safeguards should also be added.


## Part 3 - Generalise and Scale
The code in the previous parts had been designed to allow for future scalability. The number of slots and different colours just needed to add functionality for user input when creating the machine. A small update to the code of `SmallPrize` subclass of `Combo` to accomadate the new condition.

### Decisions
- To prevent the trival machines were the results are always jackpots or full houses, the minimum number of slots is set to 3.
- To prevent all jackpots the minimum number of colours is 2 and no duplicate values are allowed as the comparison is performed on the string value.
- To prevent all combinations being a small prize, k has a minimum of 2. I decided not to cap the value of k at the number of slots, to allow users to set up a machine with no small prize (by setting k higher than number of slots) if they wish.

## Additional Features
### Logging
I added a simple logging system to track the history of spins, information on the spin and rewards, payouts and remaining balances. I did not include loggers at each step as I did not want to file to be difficult to follow due to repeated information.

### Docker
I added a Dockerfile to allow the program to be run without needing python installed.

## Additional AI Usage Notes
After Part 3 I asked CoPilot to perform a comprehensive code review. Here are concerns raised and actions taken:
- --k larger than the number of slots is accepted.
    - I have mentioned I decided to leave this option open if the user wishes to have no small prize in the machine

- Pot permits invalid state for public-library usage. A zero or negative cost_to_play can result in division by zero or nonsensical payout/free-spin calculations. Negative balances can also make state transitions invalid.
    - There is no way for a user to input a value currently for cost_to_play, it will always be 100. If this changes, the safeguards will need to be added.

- Reward evaluator can return None
    - This is only true if the `Miss` subclass is not included in the combo priorities. This should not be the case, `Miss` was designed to prevent this issue.

- Container tests do not exercise application startup
    - This was a good point, my tests were all focused on the outputs of the functions. I needed one for the launch of the application.
    - This was added to the test file.

- Payout base class is not a proper abstract contract
    - I had forgot to use the `@abstractmethod` decorator to ensure each subclass contained the function.
    - This was added to `payout_method.py`