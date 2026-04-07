import subprocess
import time
import signal
import os

def runCursorAgent(prompt):
    print('Running Code Generation Agent...')

    result = subprocess.run(
        ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/orchestrator {prompt}'],
        capture_output=True,
        text=True,
        encoding='utf-8'
    )
    return result.stdout


def geeraetTestCases(prompt):
    print('Running Unit Test Case Generator Agent...')

    result = subprocess.run(
        # ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/orchestrator {prompt}','--model', 'composer-2'],
        ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/UnitTestCaseGenerator'],
        capture_output = True,
        text = True
    )   
    # print('Code Generation Agent output:\n', result.stdout)
    return result.stdout

def test_prmpt_eng(prompt):
    print('Running Test Executor Agent...')
    prompt_updated = f'{prompt}\n\n Along with this I need the test cases, followed by the documentation for the code that has been generated. Do not forget to save the test cases and the documentation in the respective files as mentioned in the instructions. Use the Agent to generate the test cases and the documentation as mentiond in the pipeline.'
    result = subprocess.run(
        ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/orchestrator {prompt_updated}'],
        capture_output=True,
        text=True,
        encoding='utf-8'
    )
    return result.stdout

if __name__ == '__main__':
    prompt = "Add new input \"ActualCompletionDate\" of datetime type. All feature of this input should be same like OwiporderNo Field even output mapping as well"

    start_time = time.time()
    # print(runCursorAgent(prompt))
    print(test_prmpt_eng(prompt))
    end_time = time.time()
    print(f'All agents completed in {end_time - start_time} seconds')