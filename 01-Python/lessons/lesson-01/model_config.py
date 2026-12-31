# Atlas AI Academy
# Week 1 - Variables and Data Types
# Author: Joel de la Llata

model_name = "Atlas"
max_tokens = 1000
temperature = 0.7
logging_enabled = True
system_prompt = None

print(model_name)
print(max_tokens)
print(temperature)
print(logging_enabled)
print(system_prompt)    

print("\nDATA TYPE INSPECTION")
print(type(model_name))
print(type(max_tokens))
print(type(temperature))
print(type(logging_enabled))
print(type(system_prompt))

# Variable reassignment example
print("\nUPDATED CONFIGURATION")
max_tokens = 2000
temperature = 0.3
logging_enabled = False
system_prompt = "You are an Enterprise AI assistant."

print(model_name)
print(max_tokens)
print(temperature)
print(logging_enabled)
print(system_prompt)

#Formatted configuration report
print("\n" + "=" * 45)
print("ATLAS AI - MODEL CONFIGURATION REPORT")
print("=" * 45)

print(f"Model Name: {model_name}")
print(f"Max Tokens: {max_tokens}")
print(f"Temperature: {temperature}")
print(f"Logging Enabled: {logging_enabled}")
print(f"System Prompt: {system_prompt}")
print("=" * 45)     

model_version = "1.0"
print(f"Model Version: {model_version}")
timeout = 30
print(f"Timeout: {timeout} seconds")
debug_mode = True
print(f"Debug Mode: {debug_mode}")
