<?php

    $title= $_POST['title'];
    $message= $_POST['msg'];

    $sql= "UPDATE web_board SET title=$title, msg=$message WHERE no=$no";
    mysqli_query($db, $sql);
?>