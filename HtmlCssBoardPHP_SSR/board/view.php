<?php
   header('Content-Type:text/html; charset=utf-8');

   //선택한 게시글을 db에서 검색하여 보여줘야함
   //선택한 게시글 번호는 GET방식으로 전달하여옴[/board/view.php?no=1]
   $no= $_GET['no'];

   //MYSQL DBMS에 접속하여 데이터 가져오기
   $db= mysqli_connect('localhost','mbca2025yoowk','mbca8248@','mbca2025yoowk');
   mysqli_query($db, 'set names utf8'); //한글깨짐 방지

   // 'web_board' 테이블에서 선택된 no에 해당하는 게시글 한줄 가져오기 위한 쿼리문
   $sql= "SELECT * FROM web_board WHERE no=$no";  
   //위 쿼리문 실행하여 결과 받기
   $result= mysqli_query($db, $sql); 

   //결과표($result)로 부터 게시글들을 한줄씩 가져와서 연관배열로 읽어오기
   $row= mysqli_fetch_array($result, MYSQLI_ASSOC);


   //읽어온 한줄테이터에서 각 칸들이ㅡ 값을 추출
   $no= $row['no'];
   $name= $row['name'];
   $title= $row['title'];
   $message= $row['msg'];
   $date= $row['date'];
   $hits= $row['hits'];
   $password= $row['password'];

   //글내용 $message는 줄바꿈 문자를 \n으로 저장하고 있음
   //사용자 화면 브라우저는 <br>태그를 써야하기에 글자변환필요
   $message= nl2br($message);

   //[추가] 조회수를 업데이트 ----------------------------------
   // if($회원이름 == $name){.......}

   //조회수 hits칸의 값을 1증가하는 쿼리문 작성
   $sql= "UPDATE web_board SET hits=hits+1 WHERE no=$no";
   mysqli_query($db, $sql);

   //--------------------------------------------------------

   //Mysql DBMS와의 연결을 종료
   mysqli_close($db);

?>


<!-- ph에서 ?? > 영역밖에 쓰면 echo효과와 같음 -->
 <?php /*include "aaa.html"*/ ?>


<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>게시판</title>

    <!-- 외부스타일시트 (.css)연결[경로 주의 ../] -->
     <link rel="stylesheet" href="../css/view.css">
     
</head>
<body>

    <!-- 콘텐츠가 표시되는 영역 -->
     <div class="board_wrap">

        <!-- 1.게시판 제목영역 -->
        <div class="board_title">
            <h2>자유게시판 - 상세글 보기</h2>
            <p>자유롭게 게시글을 작성하며 이야기를 나누세요.</p>
        </div>

        <!-- 2. 싱세글이 표시될 영역(글내용, 버튼영역) -->
         <div class="board_view_wrap">
            <!--2.1 게시글 표시 영역  -->
            <div class="board_view">
                <!-- 2.1.1 제목영역 -->
                 <div class="title">
                     <?php echo $title; ?>   
                 </div>
                 <!-- 2.1.2 (번호, 글쓴이, 작성일, 조회수) 정보가 표시된 영역 -->
                  <div class="info">
                    <!-- definition list로 항목들 만들어보기 [js 또는 php 통한 데이터의 표시] -->
                     <dl>
                        <dt>번호</dt>
                        <dd><?= $no ?></dd>
                     </dl>

                      <dl>
                        <dt>글쓴이</dt>
                        <dd><?= $name ?></dd>
                     </dl>

                      <dl>
                        <dt>작성일</dt>
                        <dd><?= $date ?></dd>

                      <dl>
                        <dt>조회수</dt>
                        <dd><?= $hits ?></dd>
                     </dl>
                  </div>

                  <!-- 2.1.3 글 내용 영역 -->
                   <div class="content">
                     <?= $message ?>

                   </div>

            </div>


            <!--2.2 버튼 영역  -->
            <div class="btn_wrap">
                <a href="../index.php">목록</a>
                <a href="./edit.php">수정</a>
            </div>


         </div>
        

    </div>    
    
</body>
</html>