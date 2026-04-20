import subprocess
import sys
import os

def run_tests(test_name: str = None, browser: str = "chromium"):
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    cmd = ["python", "-m", "pytest", "tests/", "-v"]
    
    if test_name:
        cmd.append(f"-k {test_name}")
    
    if browser:
        cmd.append(f"--browser={browser}")
    
    cmd.append("--html=reports/report.html")
    cmd.append("--self-contained-html")
    
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Test execution failed with error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run UI automation tests")
    parser.add_argument("-t", "--test", help="Run specific test (e.g., test_login)")
    parser.add_argument("-b", "--browser", default="chromium", help="Browser to use (chromium, firefox, webkit)")
    
    args = parser.parse_args()
    
    run_tests(args.test, args.browser)


"""
# 运行所有用例
python run.py

# 运行指定用例
python run.py -t test_login_and_navigation

# 指定浏览器
python run.py -b firefox
"""