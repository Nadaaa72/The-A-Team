# Propositional logic and entailment checks

def implies(p, q):
    return not p or q


def all_rows(symbols):
    rows = []

    for n in range(2 ** len(symbols)):
        row = {}

        for k in range(len(symbols)):
            row[symbols[k]] = (n // (2 ** k)) % 2 == 0

        rows.append(row)

    return rows


def kb_is_true(row, given, rules):
    for atom in given:
        if not row[atom]:
            return False

    for premises, conclusion in rules:
        all_premises = True

        for premise in premises:
            if not row[premise]:
                all_premises = False
                break

        if not implies(all_premises, row[conclusion]):
            return False

    return True


def kb_and_not_alpha_unsatisfiable(symbols, given, rules, alpha):
    for row in all_rows(symbols):
        if kb_is_true(row, given, rules) and not row[alpha]:
            return False

    return True


def entails(symbols, given, rules, alpha):
    return kb_and_not_alpha_unsatisfiable(symbols, given, rules, alpha)


def derivation_is_entailed(engine, fact, max_symbols=16):
    given = []
    rules = []
    pending = [fact]
    visited = set()

    # Collect facts and rules supporting the derivation
    while pending:
        current = pending.pop()

        if current in visited:
            continue

        visited.add(current)

        if len(visited) > max_symbols:
            return None

        for justification in engine.facts.get(current, []):
            if justification.rule is None:
                if current not in given:
                    given.append(current)
            else:
                rules.append((list(justification.premises), current))

                for premise in justification.premises:
                    pending.append(premise)

    return entails(list(visited), given, rules, fact)