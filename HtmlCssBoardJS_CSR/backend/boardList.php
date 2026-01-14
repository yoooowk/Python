<?php
header('Content-Type:application/json; charset=utf-8');

//web_board 테이블에서 모든 게시글 데이터 블러와서 json으로 응답해주기

 $db= mysqli_connect('localhost','mbca2025yoowk','mbca8248@','mbca2025yoowk');
 mysqli_query($db, 'set names utf8'); //한글깨짐 방지

$sql= "SELECT * FROM web_board ORDER BY no DESC"; //no칸의 내림 차순으로 모든 데이터
$result= mysqli_query($db, $sql);

if($result){
    $response= array();  //빈배열
    $response['status']= 200;  //응답코드 200: 서버요청 성공
    $response['response_message']= "OK";

    //총 게시글 수 
    $row_num= mysqli_num_rows($result);
    $response['total_size']= $row_num;

    //게시글 수 만큼 반복하여 연과배열 data에 넣기
    $rows= array(); //빈배열
    for($i=0; $i<$row_num; $i++){
        $row= mysqli_fetch_array($result, MYSQLI_ASSOC);
        $rows[$i]= $row;
    }
    $response['data']=$rows;

    //성공 응답 데이터를 연관배열 $response에 잘 넣어놓았음 이제 json으로 응답
    echo json_encode($response);

    
}else{
    //잘못되었다고 응답 [형식 : json]
    //php언어에서는 연관배열을 json문자열로 변환해주는 기능이 내장되어있음
    //그러니 응답할 데이터를 json으로 힘들게 만들지 말고 연관베열로 만들어서 변화하여 응답
    $response= array();  //빈배열
    $response['status']= 500;  //오류발생
    $response['response_message']= "Server ERROR";
    $response['total_size']= 0;
    $response['data']= [];

    echo json_encode($response); //연관배열 ---> json string  
}

    mysqli_close($db);

?>