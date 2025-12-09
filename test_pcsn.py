from pcsn import PCSN

agent = PCSN()
agent.ingest("Mario guadagna 1500 euro.")
agent.ingest("Ora Mario guadagna 2000 euro.")
print("Risposta:", agent.query("Quanto guadagna Mario?"))