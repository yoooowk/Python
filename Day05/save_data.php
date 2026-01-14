<?php

    header('Content-Type:text/html; charset=utf-8');

    // 사용자가 post방식으로 보낸 글씨 데이터를 받기(글제목, 글내용)
    $title= $_POST['title'];
    $message= $_POST['msg'];

    // 사용자가 보낸 파일은 별도로 받아야함
    // 실제 파일 데이터 덩어리는 임시 저장소에 저장되고
    // php문서에는 파일에 대한 정보를 가진 배열이 전달됨
    $file= $_FILES['img'];

    // 파일정보들(5개) 중에서 필요한것만 변수로 받기
    $file_name= $file['name'];
    $file_size= $file['size'];
    $temp_name= $file['tmp_name'];
    
    // 데이터들이 온전히 서버에 도착했는지 확인해보기
    echo "$title <br>";
    echo "$message <br>";
    echo "$file_name <br>";
    echo "$file_size <br>";
    echo "$temp_name <br>";
    echo "<hr>";

    // 업로드된 실제 파일은 임시저장소에 있기에 사라짐
    // 그래서 특정 폴더 위치로 이동해야함
    // 이동시킬 위치 만들기
    $dst_name= "./file/" . date('YmdHis') . $file_name; //"./file.....

    // 임시저장소($temp_name)에 파일을 원하는 위치로 이동
    $move_result= move_uploaded_file($temp_name, $dst_name); //이동결과를 리턴해줌
    if($move_result){
        echo "<p>upload success </p>";

    }else{
        echo "<p> upload fail</p>";

    }

    echo "<hr>";


    // 글씨 데이터와 파일데이터가 온전히 온것을 확인
    // 이제 데이터를 database에 저장하기

    //0. 준비) database에 게시글데이터 내용을 저장할 표(테이블:board)을 만들어 놓기
    //0. 준비)board테이블에 저장할 데이터들 확인($title, $message, $dst_name, $now)
    $now= date('Y-m-d H:i:s');

    // Mysql DBMS 을 사용한 데이터 저장작업
    //1. Mysql에 접속하기
    $db= mysqli_connect('localhost', 'mbca2025yoowk', 'mbca8248@', 'mbca2025yoowk'); //db서버주소, 접속아이디, 접속비밀번호, db명
    //2. Mysql은 기본적으로 한글이 깨짐. utf-8방식으로 문자셋을 설정해야함
    mysqli_query($db, 'set names utf8');

    //3. 원하는 CRUD작업에 대한 SQL쿼리문을 작성하고 요청(실행)
    if($file_name){
        $sql= "INSERT INTO board(title, msg, file_path, reg_date) VALUES('$title', '$message', '$dst_name', '$now')";
    }else{
        $sql= "INSERT INTO board(title, msg, reg_date) VALUES('$title', '$message', '$now')";
    }

    $result= mysqli_query($db, $sql); //실행결과를 리턴해줌

    if($result){
        echo "<h3> INSERT SUCCESS!</h3>";

    }else{
        echo "<h3> INSERT FAIL ㅜㅜ</h3>";
    }
    //4.db와 연결 종류
    mysqli_close($db);






?>