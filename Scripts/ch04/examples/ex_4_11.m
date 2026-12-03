% Example 4.11 - second order 2A -> ..., constant and variable V
t  = [0 2 4 6 8 10 14 18 24 30]';
CA = [24.06 20.26 17.40 15.12 13.68 12.30 10.20 8.86 7.31 6.22]';
v  = [1 .914 .850 .802 .759 .732 .683 .654 .621 .600]';
C0 = 24.06;  eps = -0.5;             % 2A -> R: nu = -1
G1 = 0.5*(1./CA - 1/C0);             % Eq. (4.31)
X  = 2*(1 - v);                      % conversion of A
G2 = ((1 + eps)*X./(1 - X) + eps*log(1 - X))/(2*C0);  % Eq. (4.32)
fprintf('integral: k = %.4g\n', ([G1 G2]'*t)/(t'*t))
r1 = -0.5*cdiff(t, CA);  C1 = CA(2:end-1);
r2 = -C0*cdiff(t, log(v));   % Eq. (4.14)
C2 = C0*(1 - X)./v;       C2 = C2(2:end-1);
P1 = polyfit(log(C1), log(r1), 1);  P2 = polyfit(log(C2), log(r2), 1);
fprintf('differential: n = %.2f, %.2f; k(n=2) = %.4g, %.4g\n', ...
        P1(1), P2(1), (C1.^2'*r1)/sum(C1.^4), (C2.^2'*r2)/sum(C2.^4))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
