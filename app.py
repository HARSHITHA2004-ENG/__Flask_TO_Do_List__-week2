from flask import Flask , render_template , request, redirect, url_for, session
import secrets
 
app =  Flask(__name__)
app.secret_key = secrets.token_hex(16)

@app.route('/')
def index():
    tasks = session.get('tasks', [])
    return render_template('index.html', tasks = tasks)

@app.route('/add', methods =['POST'])
def add_task():
    task = request.form.get('task')
    if task:
        tasks = session.get('tasks', [])
        tasks.append(task)
        session['tasks'] = tasks
    return  redirect(url_for('index'))

@app.route('/delete/<int:index>', methods=["POST"])
def delete_task(index):
    tasks = session.get('tasks',[])
    if 0 <= index <len(tasks):
        tasks.pop(index)
        session['tasks'] = tasks
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug = True)
