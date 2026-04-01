from env import reset, step

# simple AI
def simple_ai(email):
    email = email.lower()
    
    if "free" in email or "offer" in email:
        return "spam"
    elif "help" in email or "damaged" in email:
        return "support"
    else:
        return "sales"

# run environment
state = reset()
done = False
total_reward = 0

while not done:
    email = state["email"]
    
    action = simple_ai(email)
    
    state, reward, done, _ = step(action)
    
    total_reward += reward

print("Total Reward:", total_reward)