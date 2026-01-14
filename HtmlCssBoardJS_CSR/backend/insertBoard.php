<?php
    header('Content-Type:text/plain; charset=utf-8');

    //write.js로 부터 POST방식으로 전달될 입력값들 받기
    //단, json으로 전달되면 곧바로 $_POST에 값이 있지 않음
    $json_data= file_get_contents('php://input');

    //받은 json_data를 $_POST에 파싱하여 넣기 --json string==>연관배열
    $_POST= json_decode($json_data, true);  //두번째 파라미터 : 연관배열로 할지 여부


    $title= $_POST['title'];  //제목
    $name= $_POST['writer'];  //글쓴이
    $password= $_POST['pw'];  //비밀번호
    $message= $_POST['msg'];  //내용

    //저장되는 날짜
    $now= date('Y.m.d');
    $hits= 0;

    //"web_board"테이블에 데이터들 저장(insert)
    $db= mysqli_connect('localhost','mbca2025yoowk','mbca8248@','mbca2025yoowk'); //db 서버주소, db접속아이디, db접속비번, db명
    mysqli_query($db,'set names utf8'); //한글깨짐 방지

    $sql="INSERT INTO web_board(name, title, msg, date, hits, password) VALUES('$name','$title','$message','$now','$hits','$password')";
    $result=mysqli_query($db, $sql); //삽입요청결과를 리턴

    //요청결과에 따라 성공여부를 사용자 측에 알려주기

    if($result){
        //데이터 저장에 성공하면 사용자의 화면의 index페이지로 다시 이동시켜야함
        //echo 에 내부스크립트 코드를 만들어 응답 ***************************
        echo "글 저장에 성공했습니다.";

    }else{
        echo "글 저장에 실패했습니다.";

    }
    mysqli_close($db);


?>