<?php

$serve = "localhost";
$uid = "username";
$passwd = "password";

$conn = new mysqli($serve, $uid, $passwd);

$database = "mydatabase";

function create_connection($conn){	
	if ($conn->connect_error) {
		die("Connection failed: " . $conn->connect_error);
	}
}

function create_database($db, $conn){
	$sql = "CREATE DATABASE ". $db;
	
	if ($conn->query($sql) === TRUE) {
		echo "Database created successfully";
	} else {
		echo "Error creating database: " . $conn->error;
	}
}

function close_database($conn){
	$conn->close();
}

create_connection($conn);
create_database($database, $conn);
close_database($conn);

?>
