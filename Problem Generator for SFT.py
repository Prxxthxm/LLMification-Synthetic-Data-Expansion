import random, math, json

def random_kin1d_problem_sft():
    #Randomly pick realistic values of 3 quantities and the quantity to be tested
    quantities = ['u', 'a', 't', 's', 'v']
    temp = random.sample(quantities, 3)
    given_quantities = [x for x in quantities if x in temp]
    test_quantity = random.choice([q for q in quantities if q not in given_quantities])

    values = {}
    for q in given_quantities:
        if q in ['v', 'u']:
            values[q] = round(random.uniform(0, 100), 2)  # velocity in m/s
        elif q == 'a':
            values[q] = round(random.uniform(-20, 20), 2)  # acceleration in m/s^2
        elif q == 't':
            values[q] = round(random.uniform(1, 25), 2)  # time in seconds (non-zero)
        elif q == 's':
            values[q] = round(random.uniform(0, 1000), 2)  # displacement in meters
    
    if 'u' in values and 'v' in values and values['u'] > values['v']:
        values['u'], values['v'] = values['v'], values['u']
        if 'a' in values and values['a'] < 0:
            values['u'], values['v'] = values['v'], values['u']

    # Find the omitted variable
    all_quantities = set(['u', 'a', 't', 's', 'v'])
    used_quantities = set(given_quantities + [test_quantity])
    omitted_variable = "None"
    if len(all_quantities - used_quantities) > 0:
        omitted_variable = (all_quantities - used_quantities).pop()

    unit_map = {'s': 'm', 'u': 'm/s', 'v': 'm/s', 'a': 'm/s²', 't': 's'}
    knowns_str = ", ".join([f"{q} = {values[q]} {unit_map[q]}" for q in given_quantities])
    
    solution_steps = ""

    # Calculate the test quantity using the appropriate formula
    if test_quantity == 'v':
        if 'u' in values and 'a' in values and 't' in values:
            values['v'] = round(values['u'] + values['a'] * values['t'], 2)
            
            formula = "v = u + at"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Substitute Values: v = {values['u']} + ({values['a']}) * ({values['t']})\n"
                f"6. Solve: v = {values['u']} + {round(values['a'] * values['t'], 2)}\n"
                f"7. Final Answer: v = {values['v']} {unit_map['v']}"
            )             

        elif 'u' in values and 's' in values and 't' in values:
            values['v'] = round((2 * values['s'] / values['t']) - values['u'], 2)             
            formula = "s = ((u + v) / 2) * t"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for v: v = (2s / t) - u\n"
                f"6. Substitute Values: v = (2 * {values['s']} / {values['t']}) - {values['u']}\n"
                f"7. Solve: v = {round(2 * values['s'] / values['t'], 2)} - {values['u']}\n"
                f"8. Final Answer: v = {values['v']} {unit_map['v']}"
            )             

        elif 'u' in values and 'a' in values and 's' in values:
            inside = values['u']**2 + 2 * values['a'] * values['s']
            if inside < 0:
                return random_kin1d_problem_sft()
            values['v'] = round(math.sqrt(inside), 2)
             
            formula = "v² = u² + 2as"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Substitute Values: v² = ({values['u']})² + 2({values['a']})({values['s']})\n"
                f"6. Solve: v² = {round(values['u']**2, 2)} + {round(2 * values['a'] * values['s'], 2)} = {round(inside, 2)}\n"
                f"7. Take square root: v = {values['v']}\n"
                f"8. Final Answer: v = {values['v']} {unit_map['v']}"
            )             

        else:
            return random_kin1d_problem_sft() 

    elif test_quantity == 'u':
        if 'v' in values and 'a' in values and 't' in values:
            values['u'] = round(values['v'] - values['a'] * values['t'], 2)
             
            formula = "v = u + at"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for u: u = v - at\n"
                f"6. Substitute Values: u = {values['v']} - ({values['a']}) * ({values['t']})\n"
                f"7. Solve: u = {values['v']} - {round(values['a'] * values['t'], 2)}\n"
                f"8. Final Answer: u = {values['u']} {unit_map['u']}"
            )             

        elif 'v' in values and 's' in values and 't' in values:
            values['u'] = round((2 * values['s'] / values['t']) - values['v'], 2)             
            formula = "s = ((u + v) / 2) * t"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for u: u = (2s / t) - v\n"
                f"6. Substitute Values: u = (2 * {values['s']} / {values['t']}) - {values['v']}\n"
                f"7. Solve: u = {round(2 * values['s'] / values['t'], 2)} - {values['v']}\n"
                f"8. Final Answer: u = {values['u']} {unit_map['u']}"
            )             

        elif 'v' in values and 'a' in values and 's' in values:
            inside = values['v']**2 - 2 * values['a'] * values['s']
            if inside < 0:
                return random_kin1d_problem_sft()
            values['u'] = round(math.sqrt(inside), 2)             
            formula = "v² = u² + 2as"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for u: u² = v² - 2as\n"
                f"6. Substitute Values: u² = ({values['v']})² - 2({values['a']})({values['s']})\n"
                f"7. Solve: u² = {round(values['v']**2, 2)} - {round(2 * values['a'] * values['s'], 2)} = {round(inside, 2)}\n"
                f"8. Take square root: u = {values['u']}\n"
                f"9. Final Answer: u = {values['u']} {unit_map['u']}"
            )             

        else:
            return random_kin1d_problem_sft()

    elif test_quantity == 'a':
        if 'v' in values and 'u' in values and 't' in values:
            if values['t'] == 0:
                return random_kin1d_problem_sft()
            values['a'] = round((values['v'] - values['u']) / values['t'], 2)             
            formula = "v = u + at"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for a: a = (v - u) / t\n"
                f"6. Substitute Values: a = ({values['v']} - {values['u']}) / {values['t']}\n"
                f"7. Solve: a = {round(values['v'] - values['u'], 2)} / {values['t']}\n"
                f"8. Final Answer: a = {values['a']} {unit_map['a']}"
            )             

        elif 's' in values and 'u' in values and 't' in values:
            if values['t'] == 0:
                return random_kin1d_problem_sft()
            values['a'] = round((2 * (values['s'] - values['u'] * values['t'])) / (values['t']**2), 2)             
            formula = "s = ut + 0.5at²"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for a: a = 2(s - ut) / t²\n"
                f"6. Substitute Values: a = 2({values['s']} - {values['u']} * {values['t']}) / ({values['t']})²\n"
                f"7. Solve: a = {round(2 * (values['s'] - values['u'] * values['t']), 2)} / {round(values['t']**2, 2)}\n"
                f"8. Final Answer: a = {values['a']} {unit_map['a']}"
            )             

        elif 'v' in values and 'u' in values and 's' in values:
            if values['s'] == 0:
                return random_kin1d_problem_sft()
            values['a'] = round((values['v']**2 - values['u']**2) / (2 * values['s']), 2)             
            formula = "v² = u² + 2as"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for a: a = (v² - u²) / 2s\n"
                f"6. Substitute Values: a = (({values['v']})² - ({values['u']})²) / (2 * {values['s']})\n"
                f"7. Solve: a = {round(values['v']**2 - values['u']**2, 2)} / {round(2 * values['s'], 2)}\n"
                f"8. Final Answer: a = {values['a']} {unit_map['a']}"
            )             

        else:
            return random_kin1d_problem_sft()

    elif test_quantity == 't':
        if 'v' in values and 'u' in values and 'a' in values:
            if values['a'] == 0:
                return random_kin1d_problem_sft()
            values['t'] = round((values['v'] - values['u']) / values['a'], 2)         
            formula = "v = u + at"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for t: t = (v - u) / a\n"
                f"6. Substitute Values: t = ({values['v']} - {values['u']}) / {values['a']}\n"
                f"7. Solve: t = {round(values['v'] - values['u'], 2)} / {values['a']}\n"
                f"8. Final Answer: t = {values['t']} {unit_map['t']}"
            )             

        elif 's' in values and 'u' in values and 'a' in values:
            discriminant = values['u']**2 + 2 * values['a'] * values['s']
            if discriminant >= 0 and values['a'] != 0:
                root1 = (-values['u'] + math.sqrt(discriminant)) / values['a']
                root2 = (-values['u'] - math.sqrt(discriminant)) / values['a']
                values['t'] = round(max(root1, root2), 2)  # take the positive root
            else:
                return random_kin1d_problem_sft()            
             
            formula = "s = ut + 0.5at²"
            A = 0.5 * values['a']
            B = values['u']
            C = -values['s']
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange into quadratic form At² + Bt + C = 0:\n"
                f"   (0.5a)t² + (u)t - s = 0\n"
                f"6. Identify coefficients: A = {A}, B = {B}, C = {C}\n"
                f"7. Use quadratic formula: t = (-B ± sqrt(B² - 4AC)) / 2A\n"
                f"8. Calculate discriminant: B² - 4AC = {round(discriminant, 2)}\n"
                f"9. Solve for positive t: t = ({-B} + {round(math.sqrt(discriminant), 2)}) / {round(2 * A, 2)}\n"
                f"10. Final Answer: t = {values['t']} {unit_map['t']}"
            )
                        
        elif 's' in values and 'v' in values and 'u' in values:
            denom = (values['u'] + values['v'])
            if denom == 0:
                return random_kin1d_problem_sft()
            values['t'] = round((2 * values['s']) / denom, 2)         
            formula = "s = ((u + v) / 2) * t"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for t: t = 2s / (u + v)\n"
                f"6. Substitute Values: t = (2 * {values['s']}) / ({values['u']} + {values['v']})\n"
                f"7. Solve: t = {round(2 * values['s'], 2)} / {round(denom, 2)}\n"
                f"8. Final Answer: t = {values['t']} {unit_map['t']}"
            )             

        else:
            return random_kin1d_problem_sft()

        if values.get('t', 0) < 0:
            return random_kin1d_problem_sft()  # regenerate if time is negative

    elif test_quantity == 's':
        if 'u' in values and 'a' in values and 't' in values:
            values['s'] = round(values['u'] * values['t'] + 0.5 * values['a'] * values['t']**2, 2)
            formula = "s = ut + 0.5at²"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Substitute Values: s = ({values['u']})({values['t']}) + 0.5({values['a']})({values['t']})²\n"
                f"6. Solve: s = {round(values['u'] * values['t'], 2)} + {round(0.5 * values['a'] * values['t']**2, 2)}\n"
                f"7. Final Answer: s = {values['s']} {unit_map['s']}"
            )             

        elif 'v' in values and 'u' in values and 't' in values:
            values['s'] = round(((values['u'] + values['v']) / 2) * values['t'], 2)
            formula = "s = ((u + v) / 2) * t"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Substitute Values: s = (({values['u']} + {values['v']}) / 2) * {values['t']}\n"
                f"6. Solve: s = ({round((values['u'] + values['v']) / 2, 2)}) * {values['t']}\n"
                f"7. Final Answer: s = {values['s']} {unit_map['s']}"
            )             

        elif 'v' in values and 'u' in values and 'a' in values:
            if values['a'] == 0:
                return random_kin1d_problem_sft()
            values['s'] = round((values['v']**2 - values['u']**2) / (2 * values['a']), 2)            
            formula = "v² = u² + 2as"
            solution_steps = (
                f"1. Identify Knowns: {knowns_str}\n"
                f"2. Identify Unknown: {test_quantity}\n"
                f"3. Identify Omitted Variable: {omitted_variable}\n"
                f"4. Select Correct Formula (omits '{omitted_variable}'): {formula}\n"
                f"5. Rearrange for s: s = (v² - u²) / 2a\n"
                f"6. Substitute Values: s = (({values['v']})² - ({values['u']})²) / (2 * {values['a']})\n"
                f"7. Solve: s = {round(values['v']**2 - values['u']**2, 2)} / {round(2 * values['a'], 2)}\n"
                f"8. Final Answer: s = {values['s']} {unit_map['s']}"
            )             

        else:
            return random_kin1d_problem_sft()
            
    if solution_steps == "":
        return random_kin1d_problem_sft()

    # Introduce linguistic variations in questions
    objects = ["car", "cyclist", "runner", "train", "skateboarder", "motorcycle", "truck", "bus", "roller coaster", "spaceship", "ball"]

    start_phrases = {
        'u': [
            "starts with an initial velocity of {} m/s",
            "has an initial velocity of {} m/s",
            "is already moving at {} m/s",
            "begins with a speed of {} m/s"
        ],
        'u_zero': [
            "starts from rest",
            "is initially stationary",
            "begins at a standstill"
        ],
        's': [
            "travels a distance of {} m",
            "covers a displacement of {} m",
            "moves {} m"
        ],
        'a': [ 
            "accelerates at {} m/s²", 
            "experiences a constant acceleration of {} m/s²"
        ]
    }

    connector_phrases = {
        'u': [
            "with an initial velocity of {} m/s",
            "starting at {} m/s",
            "beginning with a speed of {} m/s"
        ],
        'a': [
            "and accelerates at {} m/s²",
            "while accelerating at a constant {} m/s²",
            "with an acceleration of {} m/s²"
        ],
        't': [
            "for {} seconds",
            "over a period of {} seconds",
            "during a {} second interval"
        ],
        's': [
            "over a distance of {} meters",
            "covering {} meters in the process",
            "for {} meters"
        ],
        'v': [
            "reaching a final velocity of {} m/s",
            "until it reaches a speed of {} m/s",
            "to a final speed of {} m/s"
        ]
    }

    question_openers = ["What is", "Calculate", "Find"]
    question_subjects = {
        'v': ["its final velocity", "its speed at the end", "the final speed in m/s"],
        'u': ["its initial velocity", "its starting speed", "the speed at time t=0 in m/s"],
        'a': ["its acceleration", "the constant acceleration in m/s²", "the rate of change of velocity"],
        't': ["the time taken", "the duration in seconds", "how long it took in seconds"],
        's': ["the displacement", "the distance covered in meters", "its total change in position"]
    }

    knowns = given_quantities.copy()

    sentence_parts = []

    # pick a sensible start_known
    start_known = ""
    if 'u' in knowns:
        start_known = 'u'
    elif 's' in knowns:
        start_known = 's'  
    elif 'a' in knowns:
        start_known = 'a'
    else:
        # Fallback if u, s, a aren't in knowns
        start_known = knowns[0]

    knowns.remove(start_known)

    selected_object = random.choice(objects)

    if start_known == 'u' and values.get('u', None) == 0:
        phrase = random.choice(start_phrases['u_zero'])
        if 'a' in knowns and 'a' in values:
            phrase = random.choice(start_phrases['a']).format(values['a'])
            knowns.remove('a')
        sentence_parts.append(f"A {selected_object} {phrase}")

    elif start_known == 'a' and values.get('u', 1) == 0:
        if 'a' not in values:
            return random_kin1d_problem_sft()
        phrase = random.choice(start_phrases['a']).format(values['a'])
        sentence_parts.append(f"A {selected_object} {phrase}")
        if 'u' in knowns: knowns.remove('u')

    else:
        if start_known not in values:
            return random_kin1d_problem_sft()
        phrase = random.choice(start_phrases.get(start_known, ["has {}"])).format(values[start_known])
        sentence_parts.append(f"A {selected_object} {phrase}")

    for i, known in enumerate(knowns):
        if known not in values:
            return random_kin1d_problem_sft()
        phrase = random.choice(connector_phrases[known])
        phrase = phrase.format(values[known])

        if i == len(knowns) - 1 and len(knowns) > 0:
            if not phrase.strip().startswith("and"):
                phrase = f"and {phrase}"
            sentence_parts.append(phrase)
        else:
            sentence_parts.append(phrase)

    opener = random.choice(question_openers)
    subject = random.choice(question_subjects[test_quantity])

    question_part = f"{opener} {subject}?"

    full_statement = ", ".join(sentence_parts)
    full_statement = full_statement.replace(", and ", " and ")

    final_question = f"{full_statement}. {question_part}"

    return final_question, solution_steps

if __name__ == "__main__":    
    num_problems = 100  # Number of SFT examples to generate
    output_file = "kinematics_sft_dataset.jsonl"
    
    print(f"Generating {num_problems} SFT examples to {output_file}...")
    
    with open(output_file, 'w') as f:
        for _ in range(num_problems):            
            prompt, soln = random_kin1d_problem_sft()
            
            sft_example = {"prompt": prompt, "solution": soln}
            f.write(json.dumps(sft_example) + "\n")
            
    print("Generation complete.")
    
    # Print the first line from the file to check
    print(f"\nDisplaying first example in {output_file}...")
    with open(output_file, 'r') as f:
        first_line = f.readline()
        if first_line:
            print(json.dumps(json.loads(first_line), indent=2))
        else:
            print(f"File {output_file} is empty.")