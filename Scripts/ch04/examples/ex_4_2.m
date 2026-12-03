% Example 4.2 - DTBP decomposition followed by the total pressure
t = [0 5 10 15 20 30 40 60]';                      % min
p = [8.00 9.59 11.03 12.32 13.49 15.48 17.09 19.46]'*1e3;  % Pa
R = 8.314; T = 428;
nuA = -1; nubar = 2;                 % A -> 2R + S
xiV = (p - p(1))/(nubar*R*T);        % Eq. (4.4), mol/m3
CA0 = p(1)/(R*T);
CA  = CA0 + nuA*xiV;                 % Eq. (4.5)
XA  = -nuA*xiV/CA0;                  % Eq. (4.3)
disp([t xiV CA XA])
