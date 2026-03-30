import subprocess
import time
from unittest import result

def programAgent(prompt):
    print('Running Code Generation Agent...')

    result = subprocess.run(
        ['cmd', '/c', 'cursor-agent', '-f', '-p', prompt,'--model', 'auto'],
        capture_output = True,
        text = True
    )
    print('Code Generation Agent output:\n', result.stdout)

    if result.returncode == 0:
        print('Code Generation Agent ran successfully')

        print("Running Doc Generation Agent...")
        p1 = subprocess.Popen(
            ['cmd', '/c', 'cursor-agent', '-f', '-p', '/DocumentationGenerator','--model', 'auto']
        )

        print("Running Test Generation Agent...")
        p2 = subprocess.Popen(
            ['cmd', '/c', 'cursor-agent', '-f', '-p', '/UnitTestCaseGenerator','--model', 'auto']
        )
    else:
        print('Error: Code Generation Agent failed')
        return None
    return [p1, p2]


def autoAgent(prompt):
    print('Running Auto Agent...')
    result = subprocess.run(
        ['cmd', '/c', 'cursor-agent', '-f', '-p', prompt,'--model', 'gpt-5.3-codex-fast'],
        capture_output = True,
        text = True
    )
    print('Auto Agent output:\n', result.stdout)
    if result.returncode == 0:
        print('Auto Agent ran successfully')
    else:
        print('Error: Auto Agent failed')
        return None
    return result.stdout

if __name__ == '__main__':
    prompt = "create a simple server in C++ to get a request and return a response. Keep thte code simple and readable. Do not use any external libraries. caeate the file in the Artifacts/UpdatedFiles/ directory and name it SimpleServer_updated.cpp"
    # start_time = time.time()
    # p1, p2 = programAgent(prompt)
    # end_time = time.time()
    # print(f'Time taken: {end_time - start_time} seconds')
    # itr = 0
    # while True:
    #     print(f'Iteration {itr}')
    #     if p1.poll() == None:
    #         print('P1 still running', p1.returncode)
    #     if p2.poll() == None:
    #         print('P2 still running', p2.returncode)

    #     if p1.returncode is not None and p2.returncode is not None:
    #         break
    #     itr += 1
    #     time.sleep(5)
    # end_time = time.time()
    # print(f'All agents completed in {end_time - start_time} seconds')

    start_time = time.time()
    autoAgent(prompt)
    end_time = time.time()
    print(f'All agents completed in {end_time - start_time} seconds')