<?php
    header('Content-Type:application/json; charset=utf-8');


//get방식으로 전달된 no값 추출
$no= $_GET['no'];

//web_board 테이블에서 no번호에 해당하는 게시글을 찾아서 json으로 응답해주기

$db= mysqli_connect('localhost','mbca2025yoowk','mbca8248@','mbca2025yoowk');
mysqli_query($db, 'set names utf8');

$sql= "SELECT * FROM web_board WHERE no=$no";
$result= mysqli_query($db, $sql);

$row= mysqli_fetch_array($result, MYSQLI_ASSOC); //한줄 데이터의 연관배열


//json응답형식으로 만들어 echo
$response= array();
$response['status']= 200;
$response['data']= $row;

echo json_encode($response);

?>

