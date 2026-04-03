import subprocess
import time

def runCursorAgent(prompt):
    print('Running Code Generation Agent...')

    result = subprocess.run(
        # ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/orchestrator {prompt}','--model', 'composer-2'],
        ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/orchestrator {prompt}'],
        capture_output = True,
        text = True
    )
    # print('Code Generation Agent output:\n', result.stdout)
    return result.stdout


if __name__ == '__main__':
    prompt = "Add new input \"ActualCompletionDate\" of datetime type. All feature of this input should be same like OwiporderNo Field even output mapping as well"

    start_time = time.time()
    print(runCursorAgent(prompt))
    end_time = time.time()
    print(f'All agents completed in {end_time - start_time} seconds')