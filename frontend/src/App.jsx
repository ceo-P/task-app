import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [taskTitle, setTaskTitle] = useState("");
  const [status, setStatus] = useState("undone");
  const [tasks, setTasks] = useState([]);
  const [filter, setFilter] = useState("all");

  const [userName, setUserName] = useState("");
  const [register_userTitle, setRegister_UserTitle] = useState("");
  const [register_passwordTitle, setRegister_PasswordTitle] = useState("");
  const [delete_userTitle, setDelete_UserTitle] = useState("");
  const [delete_passwordTitle, setDelete_PasswordTitle] = useState("");
  const [userTitle, setUserTitle] = useState("");
  const [passwordTitle, setPasswordTitle] = useState("");
  const [token, setToken] = useState(null);

  const VITE_API_URL = import.meta.env.VITE_API_URL ?? "";

  const registerUsers = () => {

    var path = VITE_API_URL + '/api/register';

    fetch(path,{
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        username: register_userTitle,
        password: register_passwordTitle,
      }),
    })
      .then((res) => res.json())
      .then(() => {
        setRegister_UserTitle("");
        setRegister_PasswordTitle("");
      })
      .catch((err) => console.error("Error:", err))
      
  };

  const loginUsers = () => {

    var path = VITE_API_URL + '/api/login';

    fetch(path,{
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        username: userTitle,
        password: passwordTitle,
      }),
    })
      .then((res) => res.json())
      .then((data) => {
        if (!data.error) {
          setUserName(userTitle);
          setUserTitle("");
          setPasswordTitle("");
          setToken(data.access_token);
        }
      })
      .catch((err) => console.error("Error:", err))
      
  };

  const deleteUsers = () => {

    var path = VITE_API_URL + '/api/usr_delete';

    fetch(path,{
      method: "DELETE",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        username: delete_userTitle,
        password: delete_passwordTitle,
      }),
    })
      .then((res) => res.json())
      .then((data) => {
        setDelete_UserTitle("");
        setDelete_PasswordTitle("");
        if (!data.error) {
          setTasks([]);
          setToken(null);
        }
      })
      .catch((err) => console.error("Error:", err))
      
  };

  const logoutUsers = () => {

    setTasks([]);
    setToken(null);
      
  };

  
  const fetchTasks = (status = '') => {
    
    var path = VITE_API_URL + '/api/tasks';

    if (status) {
      path += `?status=${encodeURIComponent(status)}`;
    }
    
    fetch(path,{
      headers: {
        Authorization: `Bearer ${token}`,
      }
    })
      .then((res) => res.json())
      .then((data) => {
          setTasks(data)
      })
      .catch((err) => console.error("Error:", err));
  };

  useEffect(() => {

    if (!token) return;

    const status = filter === 'all' ? '' : filter;
    fetchTasks(status);
  }, [filter,token]);


  const addTask = () => {

    var path = VITE_API_URL + '/api/tasks';

    fetch(path, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        task: taskTitle,
        status: status,
      }),
    })
      .then((res) => res.json())
      .then(() => {
        setTaskTitle("");
        setStatus("undone");
        fetchTasks(filter === "all" ? "" : filter);
      })
      .catch((err) => console.error("Error:", err));
  };

  const nextStatus = (current) => {
      if (current === "undone") return "in_progress";
      if (current === "in_progress") return "done";
      return "undone";
  };

  const changeStatus = (task) => {

    var path = VITE_API_URL + '/api/tasks/' + task.id;
    const updatedStatus = nextStatus(task.status);

    fetch(path, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        status: updatedStatus,
      }),
    })
      .then((res) => res.json())
      .then(() => fetchTasks(filter === "all" ? "" : filter));
  };

  const deleteTask = (id) => {

    var path = VITE_API_URL + '/api/tasks/' + id;

    fetch(path, {
      method: "DELETE",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
    })
      .then((res) => res.json())
      .then(() => fetchTasks(filter === "all" ? "" : filter))
      .catch((err) => console.error("Error:", err));
  };

  if (!token) {
    return (
      <div>
        <h1>Login</h1>

        <div>
          <input
            value={userTitle}
            onChange={(e) => setUserTitle(e.target.value)}
            placeholder="UserName"
          />

          <input
            value={passwordTitle}
            onChange={(e) => setPasswordTitle(e.target.value)}
            input type = "password"
            placeholder="Password"
          />

          <button onClick={loginUsers}>Login</button>
        </div>

        <h1>Register</h1>
        <div>
          <input
            value={register_userTitle}
            onChange={(e) => setRegister_UserTitle(e.target.value)}
            placeholder="UserName"
          />

          <input
            value={register_passwordTitle}
            onChange={(e) => setRegister_PasswordTitle(e.target.value)}
            input type = "password"
            placeholder="Password"
          />

          <button onClick={registerUsers}>Register</button>
        </div>

    </div>
    )
  }

  return (
    <><div>
      <h1>Enrolled Tasks</h1>

      <h2>S3 CICD試験中</h2>
  
      <h5>UserDelete</h5>
      <div>
        <input
          value={delete_userTitle}
          onChange={(e) => setDelete_UserTitle(e.target.value)}
          placeholder="UserName"
        />

        <input
          value={delete_passwordTitle}
          onChange={(e) => setDelete_PasswordTitle(e.target.value)}
          input type = "password"
          placeholder="Password"
        />

        <button onClick={deleteUsers}>User_Delete</button>
      </div>

      <div>
        <input
          value={taskTitle}
          onChange={(e) => setTaskTitle(e.target.value)}
          placeholder="Task title"
        />

        <select value={status} onChange={(e) => setStatus(e.target.value)}>
          <option value="undone">undone</option>
          <option value="in_progress">in_progress</option>
          <option value="done">done</option>
        </select>

        <button onClick={addTask}>ADD</button>
      </div>

      <div className="filter-button">

        <h3>Status_Filter</h3>

        <button
          onClick={() => setFilter('all')}
          className={filter === 'all' ? 'active' : ''}
        >
          ALL
        </button>
          <button
            onClick={() => setFilter('undone')}
            className={filter === 'undone' ? 'active' : ''}
          >
            Undone
        </button>
          <button
            onClick={() => setFilter('in_progress')}
            className={filter === 'in_progress' ? 'active' : ''}
          >
            In_Progress
        </button>

          <button
            onClick={() => setFilter('done')}
            className={filter === 'done' ? 'active' : ''}
          >
            Done
        </button>
      
      </div>

      <div className="Login-Info">
        <h5>こんにちは{userName}さん！</h5>
        <button onClick={logoutUsers}>Logout</button>
      </div>
      
    </div><table className="task-table">
        <thead>
          <tr>
            <th>No</th>
            <th>Name</th>
            <th>Now_Status</th>
            <th>Change</th>
            <th>Delete</th>
          </tr>
        </thead>

        <tbody>
          {tasks.map((task, index) => (
            <tr key={task.id}>
              <td>{index + 1}</td>
              <td>{task.title}</td>
              <td>{task.status}</td>
              <td>
                <button onClick={() => changeStatus(task)}>
                  {nextStatus(task.status)}
                </button>
              </td>
              <td>
                <button onClick={() => deleteTask(task.id)}>DELETE</button>
              </td>
            </tr>
          ))}

          {tasks.length === 0 && (
            <tr>
              <td colSpan="5">No tasks registered</td>
            </tr>
          )}
        </tbody>
      </table>
    </>  
  )
}

export default App;