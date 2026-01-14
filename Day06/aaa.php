<?php
header('Content-Type:text/html; charset=utf-8');
$user_name= $_GET['user_name'];
$user_password= $_GET['user_pw'];
$gender= $_GET['gender'];
$message= $_GET['msg'];
$car_brand= $_GET['brand'];

//여러줄 입력에 사요한
//

$message= nl2br($message);
//전달된 값 출력하기
echo "$user_name<br>";
echo "$user_password<br>";
echo "$message<br>";
echo "$gender<br>";
echo "$car_brand<br>";


//다중선택된 과일종류. 배열로 
$fruits= $_GET['fruits'];
//선택된 과일의 개수 취득
$num= count($fruits);

//
for($i=0; $i<$num; $i++){
    echo "$fruits[$i],";

}









?>