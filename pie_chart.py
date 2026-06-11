#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi, cgitb, mysql.connector, sys
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
# print("Content-Type:text/html; charset=utf-8\n")
Java='30'
python='10'


print("""
<html>
  <head>
    <script type="text/javascript" src="https://www.gstatic.com/charts/loader.js"></script>
      
    <script type="text/javascript">
      google.charts.load('current', {'packages':['corechart']});
      google.charts.setOnLoadCallback(drawChart);
     google.charts.setOnLoadCallback(drawChart1);

      function drawChart() {

        var data = google.visualization.arrayToDataTable([
          ['Subject', 'Marks'],
          ['Java', """+Java+"""],
          ['Python',      5],
          ['HTML',  3],
          ['Bootstrap', 3],
        
        ]);

        var options = {
          title: 'My Marks'
        };

        var chart = new google.visualization.PieChart(document.getElementById('piechart'));
        
        chart.draw(data, options);
      }

      function drawChart1() {

        var data1 = google.visualization.arrayToDataTable([
          ['Subject', 'Marks'],
          ['Java',     10],
          ['Python',  """+python+"""],
          ['HTML',  30],
          ['Bootstrap', 3],
        
        ]);

        var options1 = {
          title: 'My Marks'
        };

        var chart1 = new google.visualization.PieChart(document.getElementById('piechart1'));
        
        chart1.draw(data1, options1);
      }

    </script>
  </head>
  <body>
    <div id="piechart" style="width: 900px; height: 500px;"></div>
     <div id="piechart1" style="width: 900px; height: 500px;"></div> 
      
  </body>
</html>
""")