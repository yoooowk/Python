<?php

    header('Content-Type:text/html; charset=utf-8');
    //1. Mysql에 접속하기
    $db= mysqli_connect('localhost', 'mbca2025yoowk', 'mbca8248@', 'mbca2025yoowk'); 


    //2. 한글깨짐 방지요청
    mysqli_query($db, 'set names utf8');
    

    $user_id   = $_POST['user_id'] ?? '';
    $user_pw   = $_POST['user_pw'] ?? '';
    $user_name = $_POST['user_name'] ?? '';
    $gender    = $_POST['gender'] ?? '';
    $age       = $_POST['age'] ?? '';

    
    $hashed_pw = password_hash($user_pw, PASSWORD_DEFAULT);


    //3. 원하는 CRUD작업에 대한 쿼리문 작성 및 요청 - board테이블에 있는 모든 칸과 모든 데이터를 선택
    $sql= "SELECT * FROM board";
    $result= mysqli_query($db, $sql); //검색 쿼리에 해당하는 결과표(가상의 테이블)을 리턴해줌
    //그래서 확인하고 처리
    //혹시 커리문이 잘못되면 리턴됨
    if($result){
        echo "회원가입 성공!";
    }else{
        echo "회원가입 실패ㅜㅜ";
    }


    //4. MYSQL 접속종료
    mysqli_close($db);
      
    
    ?>