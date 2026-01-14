<?php
    header('Content-Type:application/xml; charset=utf-8');

    // php에서 다른 서버에 요청하기위한 라이브러리
    // curl : Client URL ~ CMD/TERMINAL 같은 CLI환경에서 HTTP통신을 위한 명령어

    //1. CURL라이브러리 초기화 요청하면 ..작업객체가 리턴됨
    $ch= curl_init();

    //2. curl에 설정하는 옵션들****************
    //2.1) 요청할 서버 주소 url설,저
    curl_setopt($ch, CURLOPT_URL, "http://www.w3schools.com/XML/cd_catalog.xml");

    //2.2) 요청의 응답을 받겠다 라는 설정
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);

    //2.3) POST방식사용 설정 (설정 안하면 자동 GET방식)
    //2.4) POST방식으로 보낼 데이터를 설정

    //3. 설정했으니 curl작업 실행
    $result= curl_exec($ch);

    //요청결과에  따라 사용자측(자바스크립트)에 응답해주기
    if($result==false){
        echo "실패 :" . curl_error($ch);
    }else{
        echo $result;
    }

    //4. 요청서버와 연결 닫기
    curl_close($ch);







?>