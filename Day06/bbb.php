<?php
    header('Content-Type:text/html; charset=utf-8');

    //전송된 실제 파일의 데이터 덩어리는 임시저장소에 있음(tmp/)에 위치
    //6칸짜리 배열 송장만 온다 
    $files= $_FILES['aaa'];  //파일들의 정보가 전달되어옴, 즉 2차원 배열

    // $files 의 갯수확인
    echo count($files) . "<br>"; //출력 : 6(5+1)배열
    //전송된 파일의 개수를 확인하려면  6칸의 정보중에서 아무 칸이나 잡아서 개수확인
    echo count($files['name']) . "<br>"; //선택된 파일 개수 출력
    echo "<hr>";

    //선택된 파일 개수 만큼 정보를 출력해보기
    $files_num= count($files['name']);
    
    for($i=0; $i<$files_num; $i++){
        $file_name= $files['name'][$i];
        $file_type= $files['type'][$i];
        $file_size= $files['size'][$i];
        $temp_name= $files['tmp_name'][$i];

        echo "$file_name $file_type $file_size $temp_name<br>";

        //임시저장소의 파일을 원하는 위치로 이동해야 영구히 저장
        $dst_name= './file/' . date('YmdHis') . $file_name;
        $result= move_uploaded_file($temp_name, $dst_name);
        if($result){
            echo "파일 저장 성공";
        else echo "파일 저장 실패";
        }
        echo "<hr>";





































?>