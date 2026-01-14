<?php

    header('Content-Type:text/html; charset=utf-8');

    // 사용자가 post방식으로 보낸 글씨 데이터를 받기(글제목, 글내용)
    $user_id= $_POST['user_id']??'';
    $user_pw= $_POST['user_pw']??'';
    $user_name= $_POST['user_name']??'';
    $gender= $_POST['gender']??'';
    $age= $_POST['age']??'';

    // 2. 파일 업로드 여부 확인
    $temp_name = '';
    if (isset($_FILES['img']) && $_FILES['img']['error'] === 0) {
    $temp_name = $_FILES['img']['tmp_name'];
}

    // 비밀번호 암호화 (아주 중요)
    $hashed_pw = password_hash($user_pw, PASSWORD_DEFAULT);
    
    // 데이들이 온전히 서버에 도착했는지 확인해보기
    echo "아이디: $user_id <br>";
    echo "비밀번호: $user_pw <br>";
    echo "이름: $user_name <br>";
    echo "성별: $gender <br>";
    echo "나이: $age <br>";
    echo "<hr>";

    if ($temp_name !== '') {
    echo "파일 업로드 : 있음 <br>";
} else {
    echo "파일 업로드 : 없음 <br>";
}

echo "<hr>";
echo "암호화된 비밀번호 : $hashed_pw";
?>