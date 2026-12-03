% Example 4.12 - A + B, non-equimolar feed (M = 2)
t  = [0 1 2 3 4 6 8 10 13 16]';
CA = [8.02 6.95 5.98 5.06 4.66 3.63 2.81 2.38 1.75 1.32]';
v  = [1 .949 .908 .876 .843 .802 .768 .747 .722 .706]';
CA0 = 8.02;  CB0 = 16.04;  n0 = 24.06;  nub = -1;   % V0 = 1 m3
CB = CA + (CB0 - CA0);
G1 = log(CB*CA0./(CA*CB0))/(CB0 - CA0);            % Eq. (4.33)
xi = n0*(1 - v);  nA = CA0 - xi;  nB = CB0 - xi;
G2 = ((1 + nub*CA0/n0)*log(CA0./nA) ...
      - (1 + nub*CB0/n0)*log(CB0./nB))/(CB0 - CA0); % Eq. (4.34)
fprintf('integral: k = %.4g\n', ([G1 G2]'*t)/(t'*t))
r1 = -cdiff(t, CA);  x1 = CA.*CB;
r2 = -n0*cdiff(t, log(v)); x2 = nA.*nB./v.^2;
x1 = x1(2:end-1);  x2 = x2(2:end-1);                % r = k CA CB
fprintf('differential: k = %.4g, %.4g\n', (x1'*r1)/(x1'*x1), ...
        (x2'*r2)/(x2'*x2))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
