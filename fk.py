from flask import Flask as fk, render_template as rt

site=fk(__name__)

@site.route('/')
def home():
    return rt('home.html')
@site.route('/task1')
def task_1():
    return rt('task1.html')
@site.route('/task2')
def task_2():
    return rt('task2.html')
@site.route('/task3')
def task_3():
    return rt('task3.html')

def main():
    site.run(debug=True)
if __name__=='__main__':
    main()