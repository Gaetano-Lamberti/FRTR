% Example 4.9 - zero order, constant and variable V
t  = [0 2 4 6 8 10 12 15 18 22]';
CA = [24.06 22.54 20.89 19.13 17.75 16.10 14.40 12.11 9.69 6.49]';
v  = [1 1.066 1.140 1.220 1.300 1.394 1.489 1.649 1.822 2.081]';
C0 = 24.06;  nub = 1;                % A -> 2R: nu = 1
G = [C0 - CA, C0/nub*log(v)];        % Eqs. (4.28)-(4.29)
fprintf('integral: k = %.3f\n', (t'*G)/(t'*t))
r1 = -cdiff(t, CA);         % const. V
r2 = C0/nub*cdiff(t, log(v));  % Eq. (4.14)
CA2 = C0*(2 - v)./v;                 % A at variable V
P1 = polyfit(log(CA(2:end-1)), log(r1), 1);
P2 = polyfit(log(CA2(2:end-1)), log(r2), 1);
fprintf('differential: n = %.3f, %.3f; mean r = %.3f, %.3f\n', ...
        P1(1), P2(1), mean(r1), mean(r2))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
