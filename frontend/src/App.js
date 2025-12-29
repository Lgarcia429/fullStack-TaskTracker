import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
	const [tasks, setTasks] = useState([]);
	const [newTask, setNewTask] = useState("");

	// Fetch tasks from Flask API
	useEffect(() => {
		fetch("http://127.0.0.1:5000/api/tasks")
			.then((response) => response.json())
			.then((data) => {
				// const titles = data.map((item) => item.title);
				// setTasks(titles);
				// for (let i = 0; i < data.length; i++) {
				// 	console.log(data[i].title);
				// 	setTasks(data[i].title);
				// }
				console.log(data);
				//setTasks(data[i].title);

				setTasks(data);
			});
	}, []);

	const handleAddTask = () => {
		fetch("http://127.0.0.1:5000/api/tasks", {
			method: "POST",
			headers: { "Content-Type": "application/json" },
			body: JSON.stringify({ title: newTask }),
		})
			.then((res) => res.json())
			.then((createdTask) => {
				console.log(
					"New task created:",
					"id:",
					createdTask.id,
					"title:",
					createdTask.title,
					"completed:",
					createdTask.completed
				);
				setTasks([...tasks, createdTask]);
				setNewTask("");
			});
	};

	const handleComplete = (id) => {
		console.log("All done! " + id);
		fetch(`http://127.0.0.1:5000/api/tasks/${id}`, {
			method: "PATCH",
			headers: { "Content-Type": "application/json" },
			body: JSON.stringify({ completed: true }),
		})
			.then((res) => res.json())
			.then((updatedTask) => {
				setTasks((prevTasks) =>
					prevTasks.map((task) => (task.id === id ? updatedTask : task))
				);
			});
	};

	const handleDelete = () => {
		fetch("http://127.0.0.1:5000/api/delete_all_tasks", {
			method: "DELETE",
		}).then((response) => {
			if (response.ok === true) {
				setTasks([]);
				console.log("All tasks deleted!");
			}
		});
	};

	return (
		<div className="app-container">
			<h1>Task Tracker</h1>
			<input
				type="text"
				value={newTask}
				placeholder="Enter a task..."
				onChange={(e) => setNewTask(e.target.value)}
			/>
			<button onClick={handleAddTask}>Add Task</button>
			<br></br>
			<ul>
				{tasks.map((t) => (
					<li
						key={t.id}
						className={`task-item ${t.completed ? "completed" : ""}`}
					>
						<span>{t.title}</span>
						{!t.completed && (
							<button
								className="completeButtons"
								onClick={() => handleComplete(t.id)}
							>
								Mark Completed
							</button>
						)}
					</li>
				))}
			</ul>
			<button id="deleteButton" onClick={handleDelete}>
				Delete All Tasks
			</button>

			<footer className="app-footer">Luis Garcia</footer>
		</div>
	);
}

export default App;
