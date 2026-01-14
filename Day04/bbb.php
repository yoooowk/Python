<?php

// 백엔드 php파일에서 사용자측에 보여주는(응답) 내용물이 HTML형식 이라는 것을 알려줘야함.
// 내용물이 html이라고 말하는.. 
// 한글깨짐 방지..
header('Content-Type:text/html; charset=utf-8');

// 사용자가 보낸 데이터를 받기.. POST 방식으로 보낸 데이터는 $_POST[]슈퍼전역변수에 받아져 있음
$user_id= $_POST['user_id'];
$user_pw= $_POST['user_pw'];

// 사용자 (웹브라우저)에게 출력(응답 response)
echo "아이디: $user_id <br>";
echo "비밀번호: " . $user_pw  //php언에에서는 . 연산자가 문자열의 결합 연산자임





?>